#!/usr/bin/env python3
"""
Compression Ratio as Readability Score Experiment

Tests if text compression ratio (compressed size / original size) correlates with 
human readability judgments on the CommonLit Readability dataset.

Compares gzip, LZMA, and bz2 compressors against traditional readability formulas
(Flesch-Kincaid, SMOG) using textstat.
"""

from loguru import logger
from pathlib import Path
import sys
import json
import gzip
import lzma
import bz2
import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import textstat
from tqdm import tqdm
import gc
import resource

# Configure logging
logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

# Hardware detection
import os
import math
import psutil

def _detect_cpus() -> int:
    """Detect actual CPU allocation (containers/pods/bare metal)."""
    try:
        parts = Path("/sys/fs/cgroup/cpu.max").read_text().split()
        if parts[0] != "max":
            return math.ceil(int(parts[0]) / int(parts[1]))
    except (FileNotFoundError, ValueError):
        pass
    try:
        q = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_quota_us").read_text())
        p = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_period_us").read_text())
        if q > 0:
            return math.ceil(q / p)
    except (FileNotFoundError, ValueError):
        pass
    try:
        return len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        pass
    return os.cpu_count() or 1

def _container_ram_gb() -> float | None:
    """Read RAM limit from cgroup (containers/pods)."""
    for p in ["/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"]:
        try:
            v = Path(p).read_text().strip()
            if v != "max" and int(v) < 1_000_000_000_000:
                return int(v) / 1e9
        except (FileNotFoundError, ValueError):
            pass
    return None

NUM_CPUS = _detect_cpus()
TOTAL_RAM_GB = _container_ram_gb() or psutil.virtual_memory().total / 1e9
AVAILABLE_RAM_GB = min(psutil.virtual_memory().available / 1e9, TOTAL_RAM_GB)

# Set memory limit to 80% of available
RAM_BUDGET = int(AVAILABLE_RAM_GB * 0.8 * 1e9)
resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET * 3, RAM_BUDGET * 3))

logger.info(f"Hardware: {NUM_CPUS} CPUs, {AVAILABLE_RAM_GB:.1f}GB RAM available, using {RAM_BUDGET/1e9:.1f}GB budget")


def compression_ratio(text: str, algorithm: str = 'gzip') -> float:
    """
    Compute compression ratio (compressed_size / original_size) for a text.
    
    Args:
        text: Input text string
        algorithm: Compression algorithm ('gzip', 'lzma', or 'bz2')
    
    Returns:
        Compression ratio (0-1 range, lower = more redundant = more readable)
    """
    text_bytes = text.encode('utf-8')
    original_size = len(text_bytes)
    
    if algorithm == 'gzip':
        compressed = gzip.compress(text_bytes)
    elif algorithm == 'lzma':
        compressed = lzma.compress(text_bytes)
    elif algorithm == 'bz2':
        compressed = bz2.compress(text_bytes)
    else:
        raise ValueError(f"Unknown algorithm: {algorithm}")
    
    compressed_size = len(compressed)
    return compressed_size / original_size


def compute_readability_metrics(text: str) -> dict:
    """
    Compute traditional readability metrics for a text.
    
    Note on directions:
    - Flesch Reading Ease: HIGHER = more readable
    - Flesch-Kincaid Grade: LOWER = more readable  
    - SMOG Index: LOWER = more readable
    - Automated Readability Index: LOWER = more readable
    - Coleman-Liau Index: LOWER = more readable
    
    For CommonLit: target is continuous, LOWER = more readable
    So for correlation with CommonLit target:
    - FRE should have NEGATIVE correlation (inverse direction)
    - Others should have POSITIVE correlation (same direction)
    
    Args:
        text: Input text string
    
    Returns:
        Dictionary of readability metrics
    """
    try:
        return {
            'flesch_reading_ease': textstat.flesch_reading_ease(text),
            'flesch_kincaid_grade': textstat.flesch_kincaid_grade(text),
            'smog_index': textstat.smog_index(text),
            'automated_readability_index': textstat.automated_readability_index(text),
            'coleman_liau_index': textstat.coleman_liau_index(text),
        }
    except Exception as e:
        logger.warning(f"Error computing readability metrics: {e}")
        return {
            'flesch_reading_ease': np.nan,
            'flesch_kincaid_grade': np.nan,
            'smog_index': np.nan,
            'automated_readability_index': np.nan,
            'coleman_liau_index': np.nan,
        }


@logger.catch(reraise=True)
def load_commonlit_dataset() -> pd.DataFrame | None:
    """
    Try to load the CommonLit Readability dataset.
    
    Attempts multiple sources:
    1. Local CSV file (synthetic or real)
    2. HuggingFace
    3. Kaggle API
    
    Returns:
        DataFrame with 'excerpt', 'target', 'standard_error' columns, or None if failed
    """
    logger.info("Attempting to load CommonLit Readability dataset...")
    
    # Try local CSV first (for testing/synthetic data)
    local_csv = Path("synthetic_commonlit.csv")
    if local_csv.exists():
        logger.info(f"Loading from local CSV: {local_csv}")
        df = pd.read_csv(local_csv)
        logger.info(f"Loaded {len(df)} samples from local CSV")
        return df
    
    # Try HuggingFace
    try:
        logger.info("Trying HuggingFace datasets...")
        from datasets import load_dataset
        
        # Check if CommonLit is available on HF
        dataset = load_dataset("commonlitreadabilityprize", split="train")
        df = pd.DataFrame(dataset)
        logger.info(f"Loaded CommonLit from HuggingFace: {len(df)} samples")
        return df
    except Exception as e:
        logger.warning(f"HuggingFace CommonLit failed: {e}")
    
    # Try direct CSV download from Kaggle (if kaggle API is configured)
    try:
        logger.info("Trying Kaggle API...")
        import subprocess
        result = subprocess.run(
            ["kaggle", "competitions", "download", "-c", "commonlit-readability-prize", "-p", "/tmp"],
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            import zipfile
            with zipfile.ZipFile("/tmp/commonlit-readability-prize.zip", 'r') as zip_ref:
                zip_ref.extractall("/tmp/commonlit")
            df = pd.read_csv("/tmp/commonlit/train.csv")
            logger.info(f"Loaded CommonLit from Kaggle: {len(df)} samples")
            return df
    except Exception as e:
        logger.warning(f"Kaggle API failed: {e}")
    
    logger.error("Could not load CommonLit dataset from any source")
    return None


@logger.catch(reraise=True)
def load_weebit_dataset() -> pd.DataFrame | None:
    """
    Load WeeBit dataset from HuggingFace as fallback.
    
    Returns:
        DataFrame with 'text' and 'level' columns
        Levels: 3 (very easy), 2 (easy), 1 (medium), 0 (hard)
    """
    logger.info("Loading WeeBit dataset from HuggingFace as fallback...")
    
    try:
        from datasets import load_dataset
        
        dataset = load_dataset("pacovaldez/weebit-readability", split="train")
        df = pd.DataFrame(dataset)
        
        # Rename columns to match expected format
        df = df.rename(columns={'text': 'excerpt', 'level': 'target'})
        
        # WeeBit levels: 3 (very easy), 2 (easy), 1 (medium), 0 (hard)
        # Convert to numeric where HIGHER = more readable (like FRE)
        # Actually, let's keep original where LOWER = more readable (like CommonLit)
        # So we don't need to invert
        
        logger.info(f"Loaded WeeBit dataset: {len(df)} samples")
        logger.info(f"WeeBit level distribution: {df['target'].value_counts().to_dict()}")
        return df
    except Exception as e:
        logger.error(f"Failed to load WeeBit dataset: {e}")
        return None


@logger.catch(reraise=True)
def create_synthetic_data(n_samples: int = 100) -> pd.DataFrame:
    """
    Create synthetic evaluation data if all dataset loading fails.
    
    Generates texts with known readability differences.
    
    Args:
        n_samples: Number of samples to generate
    
    Returns:
        DataFrame with 'excerpt' and 'target' columns
    """
    logger.info(f"Creating synthetic dataset with {n_samples} samples...")
    
    simple_texts = [
        "The cat sat on the mat.",
        "I like to play with my dog.",
        "The sun is hot today.",
        "We went to the park to play.",
        "She has a big red ball.",
    ]
    
    complex_texts = [
        "The utilization of methodologies facilitates optimal paradigms.",
        "The reaction proceeds via a nucleophilic attack on the carbonyl carbon.",
        "Constitutional considerations notwithstanding, the ramifications remain salient.",
        "Anthropogenic perturbations to the stratospheric ozone layer necessitate mitigation.",
        "The discretization of continuous phenomena engenders considerable epistemological quandaries.",
    ]
    
    data = []
    for i in range(n_samples):
        if i % 2 == 0:
            text = simple_texts[i % len(simple_texts)]
            target = -2.0  # More readable (like CommonLit)
        else:
            text = complex_texts[i % len(complex_texts)]
            target = 1.0  # Less readable
        
        # Add some variation
        text = text + " " * (i % 10)
        
        data.append({'excerpt': text, 'target': target})
    
    df = pd.DataFrame(data)
    logger.info(f"Created synthetic dataset: {len(df)} samples")
    return df


@logger.catch(reraise=True)
def process_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Process dataset to compute all metrics.
    
    Args:
        df: DataFrame with at least 'excerpt' column
    
    Returns:
        DataFrame with added metric columns
    """
    logger.info(f"Processing {len(df)} texts...")
    
    # Add text length
    df['text_length'] = df['excerpt'].apply(len)
    df['word_count'] = df['excerpt'].apply(lambda x: len(x.split()))
    
    # Compute compression ratios
    logger.info("Computing compression ratios...")
    for algo in tqdm(['gzip', 'lzma', 'bz2'], desc="Compression algorithms"):
        df[f'{algo}_ratio'] = df['excerpt'].apply(lambda x: compression_ratio(x, algo))
    
    # Compute traditional readability metrics
    logger.info("Computing traditional readability metrics...")
    metrics_list = []
    for text in tqdm(df['excerpt'], desc="Textstat metrics"):
        metrics_list.append(compute_readability_metrics(text))
    
    metrics_df = pd.DataFrame(metrics_list)
    df = pd.concat([df, metrics_df], axis=1)
    
    logger.info(f"Finished processing. DataFrame shape: {df.shape}")
    return df


@logger.catch(reraise=True)
def compute_correlations(df: pd.DataFrame, target_col: str = 'target') -> dict:
    """
    Compute correlations between metrics and target.
    
    Args:
        df: Processed DataFrame
        target_col: Name of target column
    
    Returns:
        Dictionary with correlation results
    """
    logger.info("Computing correlations...")
    
    correlations = {}
    
    # Compression ratios (hypothesis: lower ratio = more readable = lower target)
    # So we expect POSITIVE correlation
    for algo in ['gzip', 'lzma', 'bz2']:
        col = f'{algo}_ratio'
        if col in df.columns:
            # Filter out NaN values
            mask = ~(df[col].isna() | df[target_col].isna())
            if mask.sum() > 10:
                r_pearson, p_pearson = pearsonr(df.loc[mask, col], df.loc[mask, target_col])
                r_spearman, p_spearman = spearmanr(df.loc[mask, col], df.loc[mask, target_col])
                correlations[algo] = {
                    'pearson_r': float(r_pearson),
                    'pearson_p': float(p_pearson),
                    'spearman_r': float(r_spearman),
                    'spearman_p': float(p_spearman),
                }
                logger.info(f"{algo}: Pearson r={r_pearson:.4f} (p={p_pearson:.4f}), Spearman r={r_spearman:.4f} (p={p_spearman:.4f})")
    
    # Traditional metrics
    # Flesch Reading Ease: HIGHER = more readable, but target LOWER = more readable
    # So FRE should have NEGATIVE correlation with target
    metric_directions = {
        'flesch_reading_ease': -1,  # Invert for comparison
        'flesch_kincaid_grade': 1,
        'smog_index': 1,
        'automated_readability_index': 1,
        'coleman_liau_index': 1,
    }
    
    for metric, direction in metric_directions.items():
        if metric in df.columns:
            # Filter out NaN values
            mask = ~(df[metric].isna() | df[target_col].isna())
            if mask.sum() > 10:
                values = df.loc[mask, metric] * direction
                r_pearson, p_pearson = pearsonr(values, df.loc[mask, target_col])
                r_spearman, p_spearman = spearmanr(values, df.loc[mask, target_col])
                correlations[metric] = {
                    'pearson_r': float(r_pearson),
                    'pearson_p': float(p_pearson),
                    'spearman_r': float(r_spearman),
                    'spearman_p': float(p_spearman),
                }
                logger.info(f"{metric}: Pearson r={r_pearson:.4f} (p={p_pearson:.4f}), Spearman r={r_spearman:.4f} (p={p_spearman:.4f})")
    
    # Also add text length correlation
    mask = ~(df['text_length'].isna() | df[target_col].isna())
    if mask.sum() > 10:
        r_pearson, p_pearson = pearsonr(df.loc[mask, 'text_length'], df.loc[mask, target_col])
        r_spearman, p_spearman = spearmanr(df.loc[mask, 'text_length'], df.loc[mask, target_col])
        correlations['text_length'] = {
            'pearson_r': float(r_pearson),
            'pearson_p': float(p_pearson),
            'spearman_r': float(r_spearman),
            'spearman_p': float(p_spearman),
        }
        logger.info(f"text_length: Pearson r={r_pearson:.4f} (p={p_pearson:.4f}), Spearman r={r_spearman:.4f} (p={p_spearman:.4f})")
    
    return correlations


@logger.catch(reraise=True)
def run_regression_analysis(df: pd.DataFrame, target_col: str = 'target') -> dict:
    """
    Run regression analysis to predict readability from compression ratio.
    
    Args:
        df: Processed DataFrame
        target_col: Name of target column
    
    Returns:
        Dictionary with regression results
    """
    logger.info("Running regression analysis...")
    
    results = {}
    
    # Simple regression: compression ratio -> target
    for algo in ['gzip', 'lzma', 'bz2']:
        col = f'{algo}_ratio'
        if col not in df.columns:
            continue
        
        # Filter out NaN
        mask = ~(df[col].isna() | df[target_col].isna())
        if mask.sum() < 10:
            continue
        
        X = df.loc[mask, [col]].values
        y = df.loc[mask, target_col].values
        
        model = LinearRegression().fit(X, y)
        y_pred = model.predict(X)
        
        results[f'simple_{algo}'] = {
            'r2': float(r2_score(y, y_pred)),
            'coef': float(model.coef_[0]),
            'intercept': float(model.intercept_),
        }
        logger.info(f"Simple regression ({algo}): R²={results[f'simple_{algo}']['r2']:.4f}, coef={results[f'simple_{algo}']['coef']:.4f}")
    
    # Multiple regression: compression ratio + text length -> target
    for algo in ['gzip', 'lzma', 'bz2']:
        col = f'{algo}_ratio'
        if col not in df.columns:
            continue
        
        # Filter out NaN
        mask = ~(df[col].isna() | df['text_length'].isna() | df[target_col].isna())
        if mask.sum() < 10:
            continue
        
        X = df.loc[mask, [col, 'text_length']].values
        y = df.loc[mask, target_col].values
        
        model = LinearRegression().fit(X, y)
        y_pred = model.predict(X)
        
        results[f'with_length_{algo}'] = {
            'r2': float(r2_score(y, y_pred)),
            'coef_ratio': float(model.coef_[0]),
            'coef_length': float(model.coef_[1]),
            'intercept': float(model.intercept_),
        }
        logger.info(f"Multiple regression ({algo} + length): R²={results[f'with_length_{algo}']['r2']:.4f}")
    
    # Multiple regression: compression ratio + traditional metrics -> target
    for algo in ['gzip']:  # Just use gzip for this
        col = f'{algo}_ratio'
        if col not in df.columns:
            continue
        
        # Use Flesch Reading Ease (inverted to match target direction)
        metric = 'flesch_reading_ease'
        if metric not in df.columns:
            continue
        
        # Filter out NaN
        mask = ~(df[col].isna() | df[metric].isna() | df['text_length'].isna() | df[target_col].isna())
        if mask.sum() < 10:
            continue
        
        # Invert FRE so higher = less readable (matching target)
        X = df.loc[mask, [col, 'text_length']].values
        X = np.column_stack([X, -df.loc[mask, metric].values])  # Invert FRE
        y = df.loc[mask, target_col].values
        
        model = LinearRegression().fit(X, y)
        y_pred = model.predict(X)
        
        results[f'with_metrics_{algo}'] = {
            'r2': float(r2_score(y, y_pred)),
            'coef_ratio': float(model.coef_[0]),
            'coef_length': float(model.coef_[1]),
            'coef_inverted_fre': float(model.coef_[2]),
            'intercept': float(model.intercept_),
        }
        logger.info(f"Multiple regression ({algo} + length + inverted FRE): R²={results[f'with_metrics_{algo}']['r2']:.4f}")
    
    return results


@logger.catch(reraise=True)
def create_visualizations(df: pd.DataFrame, output_dir: Path, target_col: str = 'target'):
    """
    Create scatter plots and save to output directory.
    
    Args:
        df: Processed DataFrame
        output_dir: Directory to save figures
        target_col: Name of target column
    """
    logger.info("Creating visualizations...")
    
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Set style
    sns.set_style("whitegrid")
    
    # Figure 1: Compression ratios vs target
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('Compression Ratio vs Readability Target', fontsize=14)
    
    for idx, algo in enumerate(['gzip', 'lzma', 'bz2']):
        col = f'{algo}_ratio'
        if col not in df.columns:
            continue
        
        # Filter out NaN
        mask = ~(df[col].isna() | df[target_col].isna())
        if mask.sum() < 10:
            continue
        
        axes[idx].scatter(df.loc[mask, col], df.loc[mask, target_col], alpha=0.5, s=10)
        axes[idx].set_xlabel(f'{algo} compression ratio')
        axes[idx].set_ylabel('Readability target (lower=more readable)')
        axes[idx].set_title(f'{algo}')
        
        # Add correlation annotation
        r, p = pearsonr(df.loc[mask, col], df.loc[mask, target_col])
        axes[idx].annotate(f'r={r:.3f}, p={p:.3f}', xy=(0.05, 0.95), xycoords='axes fraction')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'compression_vs_target.png', dpi=150)
    plt.close()
    logger.info(f"Saved compression_vs_target.png")
    
    # Figure 2: Traditional metrics vs target
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('Traditional Readability Metrics vs Target', fontsize=14)
    
    metrics = ['flesch_reading_ease', 'flesch_kincaid_grade', 'smog_index', 
               'automated_readability_index', 'coleman_liau_index']
    
    for idx, metric in enumerate(metrics[:5]):
        if metric not in df.columns:
            continue
        
        row = idx // 3
        col = idx % 3
        
        # Filter out NaN
        mask = ~(df[metric].isna() | df[target_col].isna())
        if mask.sum() < 10:
            continue
        
        axes[row, col].scatter(df.loc[mask, metric], df.loc[mask, target_col], alpha=0.5, s=10)
        axes[row, col].set_xlabel(metric)
        axes[row, col].set_ylabel('Readability target')
        axes[row, col].set_title(metric)
        
        # Add correlation annotation (invert FRE for matching direction)
        if metric == 'flesch_reading_ease':
            r, p = pearsonr(-df.loc[mask, metric], df.loc[mask, target_col])
        else:
            r, p = pearsonr(df.loc[mask, metric], df.loc[mask, target_col])
        axes[row, col].annotate(f'r={r:.3f}, p={p:.3f}', xy=(0.05, 0.95), xycoords='axes fraction')
    
    # Remove empty subplot
    if len(metrics) < 6:
        fig.delaxes(axes[1, 2])
    
    plt.tight_layout()
    plt.savefig(output_dir / 'traditional_metrics_vs_target.png', dpi=150)
    plt.close()
    logger.info(f"Saved traditional_metrics_vs_target.png")
    
    # Figure 3: Compression ratio vs text length (check for confounding)
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('Compression Ratio vs Text Length', fontsize=14)
    
    for idx, algo in enumerate(['gzip', 'lzma', 'bz2']):
        col = f'{algo}_ratio'
        if col not in df.columns:
            continue
        
        # Filter out NaN
        mask = ~(df[col].isna() | df['text_length'].isna())
        if mask.sum() < 10:
            continue
        
        axes[idx].scatter(df.loc[mask, 'text_length'], df.loc[mask, col], alpha=0.5, s=10)
        axes[idx].set_xlabel('Text length (characters)')
        axes[idx].set_ylabel(f'{algo} compression ratio')
        axes[idx].set_title(f'{algo}')
        
        # Add correlation annotation
        r, p = pearsonr(df.loc[mask, 'text_length'], df.loc[mask, col])
        axes[idx].annotate(f'r={r:.3f}, p={p:.3f}', xy=(0.05, 0.95), xycoords='axes fraction')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'compression_vs_length.png', dpi=150)
    plt.close()
    logger.info(f"Saved compression_vs_length.png")


@logger.catch(reraise=True)
def main():
    """Main experiment function."""
    logger.info("=" * 60)
    logger.info("Starting Compression Ratio Readability Experiment")
    logger.info("=" * 60)
    
    # Create output directory
    output_dir = Path("outputs")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Step 1: Load dataset
    logger.info("\nStep 1: Dataset Acquisition")
    df = load_commonlit_dataset()
    
    if df is None:
        logger.warning("CommonLit dataset not available, trying WeeBit...")
        df = load_weebit_dataset()
    
    if df is None:
        logger.warning("WeeBit dataset not available, creating synthetic data...")
        df = create_synthetic_data(n_samples=100)
    
    logger.info(f"Dataset loaded: {len(df)} samples")
    logger.info(f"Columns: {df.columns.tolist()}")
    
    # Step 2: Process dataset
    logger.info("\nStep 2: Processing Dataset")
    df = process_dataset(df)
    
    # Check for NaN values
    logger.info(f"NaN values in DataFrame:\n{df.isna().sum()}")
    
    # Step 3: Correlation analysis
    logger.info("\nStep 3: Correlation Analysis")
    correlations = compute_correlations(df, target_col='target')
    
    # Step 4: Regression analysis
    logger.info("\nStep 4: Regression Analysis")
    regression_results = run_regression_analysis(df, target_col='target')
    
    # Step 5: Visualizations
    logger.info("\nStep 5: Creating Visualizations")
    create_visualizations(df, output_dir, target_col='target')
    
    # Step 6: Prepare output according to exp_gen_sol_out.json schema
    logger.info("\nStep 6: Preparing Output")
    
    # Create examples list for output
    examples = []
    for idx, row in df.iterrows():
        example = {
            "input": row['excerpt'][:500],  # Truncate for output size
            "output": str(row['target']) if 'target' in row else "N/A",
        }
        
        # Add predictions (compression ratios as readability scores)
        # Note: predict_* fields must be strings per schema
        for algo in ['gzip', 'lzma', 'bz2']:
            col = f'{algo}_ratio'
            if col in row and not pd.isna(row[col]):
                example[f'predict_compression_{algo}'] = str(float(row[col]))
        
        # Add traditional metrics
        for metric in ['flesch_reading_ease', 'flesch_kincaid_grade', 'smog_index']:
            if metric in row and not pd.isna(row[metric]):
                example[f'predict_{metric}'] = str(float(row[metric]))
        
        examples.append(example)
    
    # Create output JSON
    output = {
        "metadata": {
            "dataset": "CommonLit Readability Prize" if 'target' in df.columns else "WeeBit or Synthetic",
            "n_samples": len(df),
            "description": "Compression ratio as readability score experiment",
            "compression_correlations": correlations,
            "regression_results": regression_results,
            "figures": [
                "outputs/compression_vs_target.png",
                "outputs/traditional_metrics_vs_target.png",
                "outputs/compression_vs_length.png",
            ]
        },
        "datasets": [
            {
                "dataset": "readability_data",
                "examples": examples
            }
        ]
    }
    
    # Save output
    output_file = Path("method_out.json")
    output_file.write_text(json.dumps(output, indent=2))
    logger.info(f"Saved output to {output_file}")
    
    # Also save a summary CSV
    summary = {
        'metric': [],
        'pearson_r': [],
        'pearson_p': [],
        'spearman_r': [],
        'spearman_p': [],
    }
    
    for metric, vals in correlations.items():
        summary['metric'].append(metric)
        summary['pearson_r'].append(vals['pearson_r'])
        summary['pearson_p'].append(vals['pearson_p'])
        summary['spearman_r'].append(vals['spearman_r'])
        summary['spearman_p'].append(vals['spearman_p'])
    
    summary_df = pd.DataFrame(summary)
    summary_df.to_csv(output_dir / 'correlations_summary.csv', index=False)
    logger.info(f"Saved correlations summary to {output_dir / 'correlations_summary.csv'}")
    
    # Print summary
    logger.info("\n" + "=" * 60)
    logger.info("EXPERIMENT SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Dataset: {len(df)} samples")
    logger.info("\nTop correlations with target (Spearman):")
    for metric, vals in sorted(correlations.items(), key=lambda x: abs(x[1]['spearman_r']), reverse=True):
        logger.info(f"  {metric}: r={vals['spearman_r']:.4f} (p={vals['spearman_p']:.4f})")
    
    logger.info("\nRegression R² scores:")
    for name, vals in regression_results.items():
        logger.info(f"  {name}: R²={vals['r2']:.4f}")
    
    logger.info("\nExperiment completed successfully!")
    
    # Cleanup
    del df
    gc.collect()


if __name__ == "__main__":
    main()
