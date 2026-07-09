#!/usr/bin/env python3
"""
Compression-Based Readability Scoring Experiment

Tests whether text compression ratio correlates with human readability judgments
across 4 benchmark datasets: CommonLit, OneStopEnglish, Wikilarge, and agentlans.

Implements:
- Compression ratio via gzip, LZMA, bz2
- Traditional readability formulas (FRE, FKGL, SMOG, ARI, CLI)
- Correlation analysis with bootstrap confidence intervals
- Regression analysis for complementarity testing
"""

import json
import gzip
import lzma
import bz2
import zlib
import gc
import sys
import math
import os
import resource
import argparse
import psutil
from pathlib import Path
from typing import Optional, Dict, List, Tuple, Any
from dataclasses import dataclass
from loguru import logger
import numpy as np
from scipy import stats
from scipy.stats import pearsonr, spearmanr
import pandas as pd
import textstat
from tqdm import tqdm
import warnings
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor, as_completed

warnings.filterwarnings('ignore')

# ============================================================================
# Hardware Detection
# ============================================================================

def _detect_cpus() -> int:
    """Detect actual CPU allocation (containers/pods/bare metal)."""
    try:
        parts = Path("/sys/fs/cgroup/cpu.max").read_text().split()
        if parts[0] != "max":
            return max(1, math.ceil(int(parts[0]) / int(parts[1])))
    except (FileNotFoundError, ValueError):
        pass
    try:
        q = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_quota_us").read_text())
        p = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_period_us").read_text())
        if q > 0:
            return max(1, math.ceil(q / p))
    except (FileNotFoundError, ValueError):
        pass
    try:
        return len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        pass
    return os.cpu_count() or 1


def _container_ram_gb() -> Optional[float]:
    """Read RAM limit from cgroup."""
    for p in ["/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"]:
        try:
            v = Path(p).read_text().strip()
            if v != "max" and int(v) < 1_000_000_000_000:
                return int(v) / 1e9
        except (FileNotFoundError, ValueError):
            pass
    return None


NUM_CPUS = _detect_cpus()
TOTAL_RAM_GB = _container_ram_gb() or (psutil.virtual_memory().total / 1e9)
AVAILABLE_RAM_GB = min(psutil.virtual_memory().available / 1e9, TOTAL_RAM_GB)

# Set memory limit to 80% of available
RAM_BUDGET = int(AVAILABLE_RAM_GB * 0.8 * 1e9)
resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET * 3, RAM_BUDGET * 3))

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")


# ============================================================================
# Data Structures
# ============================================================================

@dataclass
class CorrelationResult:
    """Store correlation results with confidence intervals."""
    pearson_r: float
    pearson_p: float
    spearman_r: float
    spearman_p: float
    ci_95_lower: float
    ci_95_upper: float
    bootstrap_samples: int


@dataclass
class DatasetMetrics:
    """Store all metrics for a single text example."""
    text: str
    readability_score: float
    compression_gzip: float
    compression_lzma: float
    compression_bz2: float
    fre: float
    fkgl: float
    smog: float
    ari: float
    cli: float


# ============================================================================
# Compression Ratio Computation
# ============================================================================

def compression_ratio(text: str, algorithm: str = 'gzip') -> float:
    """
    Compute compression ratio = compressed_size / original_size.
    
    For very short texts, compression headers dominate and ratio can exceed 1.0.
    We return the raw ratio (can be >1) since relative ordering still matters.
    For long texts, ratio will be in [0, 1] as expected.
    
    Args:
        text: Input text to compress
        algorithm: Compression algorithm ('gzip', 'lzma', 'bz2')
    
    Returns:
        Compression ratio (can be >1 for short texts due to headers)
    """
    if not text or len(text) < 5:
        return 1.0
    
    try:
        original = text.encode('utf-8', errors='ignore')
        if len(original) == 0:
            return 1.0
        
        if algorithm == 'gzip':
            compressed = gzip.compress(original, compresslevel=9)
        elif algorithm == 'lzma':
            compressed = lzma.compress(original, preset=9)
        elif algorithm == 'bz2':
            compressed = bz2.compress(original, compresslevel=9)
        else:
            raise ValueError(f"Unknown algorithm: {algorithm}")
        
        ratio = len(compressed) / len(original)
        return ratio
    except Exception as e:
        logger.debug(f"Compression failed for {algorithm}: {e}")
        return 1.0


def compute_compression_ratios(text: str) -> Dict[str, float]:
    """Compute compression ratios for all algorithms."""
    return {
        'gzip': compression_ratio(text, 'gzip'),
        'lzma': compression_ratio(text, 'lzma'),
        'bz2': compression_ratio(text, 'bz2'),
    }


# ============================================================================
# Traditional Readability Formulas
# ============================================================================

def compute_readability_formulas(text: str) -> Dict[str, float]:
    """
    Compute traditional readability formulas using textstat.
    
    Returns:
        Dictionary with FRE, FKGL, SMOG, ARI, CLI scores.
        Higher values = harder text for all formulas (normalized).
    """
    results = {
        'fre': np.nan,
        'fkgl': np.nan,
        'smog': np.nan,
        'ari': np.nan,
        'cli': np.nan,
    }
    
    if not text or len(text) < 10:
        return results
    
    try:
        # Flesch Reading Ease (higher = easier, so negate for consistent direction)
        fre = textstat.flesch_reading_ease(text)
        if not np.isnan(fre):
            results['fre'] = -fre  # Negate so higher = harder (consistent direction)
        
        # Flesch-Kincaid Grade Level (higher = harder)
        fkgl = textstat.flesch_kincaid_grade(text)
        if not np.isnan(fkgl):
            results['fkgl'] = fkgl
        
        # SMOG Index (higher = harder)
        smog = textstat.smog_index(text)
        if not np.isnan(smog):
            results['smog'] = smog
        
        # Automated Readability Index (higher = harder)
        ari = textstat.automated_readability_index(text)
        if not np.isnan(ari):
            results['ari'] = ari
        
        # Coleman-Liau Index (higher = harder)
        cli = textstat.coleman_liau_index(text)
        if not np.isnan(cli):
            results['cli'] = cli
            
    except Exception as e:
        logger.debug(f"Readability formula failed: {e}")
    
    return results


# ============================================================================
# Bootstrap Correlation
# ============================================================================

def bootstrap_correlation(
    x: np.ndarray,
    y: np.ndarray,
    method: str = 'pearson',
    n_bootstrap: int = 1000,
    random_seed: int = 42
) -> Tuple[float, float, float, float]:
    """
    Compute correlation with bootstrap confidence intervals.
    
    Returns:
        (correlation, p_value, ci_lower, ci_upper)
    """
    rng = np.random.RandomState(random_seed)
    
    # Compute original correlation
    if method == 'pearson':
        r, p = pearsonr(x, y)
    else:  # spearman
        r, p = spearmanr(x, y)
    
    # Bootstrap
    n = len(x)
    bootstrap_rs = []
    
    for _ in range(n_bootstrap):
        idx = rng.choice(n, size=n, replace=True)
        x_b = x[idx]
        y_b = y[idx]
        
        if method == 'pearson':
            r_b, _ = pearsonr(x_b, y_b)
        else:
            r_b, _ = spearmanr(x_b, y_b)
        
        if not np.isnan(r_b):
            bootstrap_rs.append(r_b)
    
    if len(bootstrap_rs) < 50:
        return r, p, np.nan, np.nan
    
    ci_lower = np.percentile(bootstrap_rs, 2.5)
    ci_upper = np.percentile(bootstrap_rs, 97.5)
    
    return r, p, ci_lower, ci_upper


# ============================================================================
# Parallel Processing Helpers
# ============================================================================

def compute_metrics_for_text(text: str) -> Dict[str, float]:
    """
    Compute all metrics for a single text. 
    This function is designed to be called in parallel.
    """
    result = {}
    
    # Compression ratios
    comp = compute_compression_ratios(text)
    result['comp_gzip'] = comp['gzip']
    result['comp_lzma'] = comp['lzma']
    result['comp_bz2'] = comp['bz2']
    
    # Readability formulas
    read = compute_readability_formulas(text)
    result['fre'] = read['fre']
    result['fkgl'] = read['fkgl']
    result['smog'] = read['smog']
    result['ari'] = read['ari']
    result['cli'] = read['cli']
    
    return result


def process_texts_parallel(texts: List[str], n_workers: int = 4) -> List[Dict]:
    """
    Process texts in parallel using ProcessPoolExecutor.
    Uses 'spawn' context to avoid issues with loguru.
    """
    results = []
    ctx = mp.get_context('spawn')
    
    with ProcessPoolExecutor(max_workers=n_workers, mp_context=ctx) as pool:
        futures = {pool.submit(compute_metrics_for_text, text): i for i, text in enumerate(texts)}
        
        for future in tqdm(as_completed(futures), total=len(texts), desc="Computing metrics (parallel)"):
            idx = futures[future]
            try:
                result = future.result(timeout=30)
                results.append((idx, result))
            except Exception as e:
                logger.debug(f"Failed to process text {idx}: {e}")
                results.append((idx, None))
    
    # Sort by index to maintain order
    results.sort(key=lambda x: x[0])
    return [r[1] for r in results]

def load_dataset(filepath: str) -> List[Dict]:
    """Load dataset from JSON file."""
    with open(filepath, 'r') as f:
        data = json.load(f)
    return data['datasets']


def extract_examples(dataset: Dict) -> Tuple[List[str], List[float], Dict]:
    """
    Extract texts and readability scores from a dataset.
    
    Returns:
        (texts, scores, metadata_dict)
    """
    dataset_name = dataset['dataset']
    examples = dataset['examples']
    
    texts = []
    scores = []
    metadata = {'dataset_name': dataset_name, 'n_examples': len(examples)}
    
    for ex in examples:
        text = ex.get('input', '')
        
        if dataset_name == 'commonlit_test':
            # readability_score: higher = easier (less negative)
            score = float(ex.get('metadata_readability_score', ex.get('output', 0)))
        elif dataset_name == 'agentlans_readability':
            # grade level: higher = harder
            score = float(ex.get('metadata_grade', ex.get('output', 0)))
        elif dataset_name == 'onestop_english':
            # reading level: 0=elementary, 1=intermediate, 2=advanced
            # Higher level = harder reading
            score = float(ex.get('metadata_reading_level', ex.get('output', 0)))
        elif dataset_name == 'wikilarge':
            # complexity label: 1 = complex (hard), paired with simple version
            # We'll use this differently - store both versions
            score = float(ex.get('output', 1))
        else:
            score = float(ex.get('output', 0))
        
        texts.append(text)
        scores.append(score)
    
    return texts, scores, metadata


# ============================================================================
# Main Processing
# ============================================================================

def process_dataset(
    dataset: Dict,
    n_bootstrap: int = 1000
) -> Dict[str, Any]:
    """
    Process a single dataset: compute all metrics and correlations.
    
    Returns:
        Dictionary with all results for this dataset, including per-example predictions.
    """
    dataset_name = dataset['dataset']
    logger.info(f"Processing dataset: {dataset_name}")
    
    texts, scores, metadata = extract_examples(dataset)
    
    # For wikilarge, handle paired complexity
    if dataset_name == 'wikilarge':
        return process_wikilarge(dataset)
    
    n = len(texts)
    logger.info(f"  {n} examples")
    
    # Compute metrics in parallel
    n_workers = min(NUM_CPUS, 8)  # Don't use all CPUs
    logger.info(f"  Processing {n} texts with {n_workers} workers (parallel)")
    
    all_metrics = process_texts_parallel(texts, n_workers=n_workers)
    
    # Extract results
    compression_gzip = []
    compression_lzma = []
    compression_bz2 = []
    fre_scores_list = []
    fkgl_scores_list = []
    smog_scores_list = []
    ari_scores_list = []
    cli_scores_list = []
    
    for metrics in all_metrics:
        if metrics is None:
            # Failed to compute - use NaN
            compression_gzip.append(np.nan)
            compression_lzma.append(np.nan)
            compression_bz2.append(np.nan)
            fre_scores_list.append(np.nan)
            fkgl_scores_list.append(np.nan)
            smog_scores_list.append(np.nan)
            ari_scores_list.append(np.nan)
            cli_scores_list.append(np.nan)
        else:
            compression_gzip.append(metrics.get('comp_gzip', np.nan))
            compression_lzma.append(metrics.get('comp_lzma', np.nan))
            compression_bz2.append(metrics.get('comp_bz2', np.nan))
            fre_scores_list.append(metrics.get('fre', np.nan))
            fkgl_scores_list.append(metrics.get('fkgl', np.nan))
            smog_scores_list.append(metrics.get('smog', np.nan))
            ari_scores_list.append(metrics.get('ari', np.nan))
            cli_scores_list.append(metrics.get('cli', np.nan))
    
    # Store per-example predictions
    per_example_predictions = []
    for i in range(n):
        per_example_predictions.append({
            'compression_gzip': compression_gzip[i] if not np.isnan(compression_gzip[i]) else None,
            'compression_lzma': compression_lzma[i] if not np.isnan(compression_lzma[i]) else None,
            'compression_bz2': compression_bz2[i] if not np.isnan(compression_bz2[i]) else None,
            'fre': fre_scores_list[i] if not np.isnan(fre_scores_list[i]) else None,
            'fkgl': fkgl_scores_list[i] if not np.isnan(fkgl_scores_list[i]) else None,
        })
    
    # Convert to numpy arrays
    scores_arr = np.array(scores)
    comp_gzip_arr = np.array(compression_gzip)
    comp_lzma_arr = np.array(compression_lzma)
    comp_bz2_arr = np.array(compression_bz2)
    fre_arr = np.array(fre_scores)
    fkgl_arr = np.array(fkgl_scores)
    smog_arr = np.array(smog_scores)
    ari_arr = np.array(ari_scores)
    cli_arr = np.array(cli_scores)
    
    # Compute correlations
    results = {}
    
    # Compression ratios
    for name, arr in [('gzip', comp_gzip_arr), ('lzma', comp_lzma_arr), ('bz2', comp_bz2_arr)]:
        valid_mask = ~(np.isnan(arr) | np.isnan(scores_arr))
        if valid_mask.sum() < 10:
            results[f'compression_{name}'] = {'pearson_r': np.nan, 'pearson_p': np.nan,
                                               'spearman_r': np.nan, 'spearman_p': np.nan,
                                               'ci_95': [np.nan, np.nan], 'bootstrap_samples': 0}
            continue
        
        x_valid = arr[valid_mask]
        y_valid = scores_arr[valid_mask]
        
        pr, pp, ci_low, ci_high = bootstrap_correlation(x_valid, y_valid, 'pearson', n_bootstrap)
        sr, sp, _, _ = bootstrap_correlation(x_valid, y_valid, 'spearman', n_bootstrap)
        
        results[f'compression_{name}'] = {
            'pearson_r': float(pr),
            'pearson_p': float(pp),
            'spearman_r': float(sr),
            'spearman_p': float(sp),
            'ci_95': [float(ci_low), float(ci_high)],
            'bootstrap_samples': n_bootstrap,
            'n_valid': int(valid_mask.sum())
        }
    
    # Traditional formulas
    for name, arr in [('FRE', fre_arr), ('FKGL', fkgl_arr), ('SMOG', smog_arr),
                       ('ARI', ari_arr), ('CLI', cli_arr)]:
        valid_mask = ~(np.isnan(arr) | np.isnan(scores_arr))
        if valid_mask.sum() < 10:
            results[name] = {'pearson_r': np.nan, 'pearson_p': np.nan,
                              'spearman_r': np.nan, 'spearman_p': np.nan,
                              'ci_95': [np.nan, np.nan], 'bootstrap_samples': 0}
            continue
        
        x_valid = arr[valid_mask]
        y_valid = scores_arr[valid_mask]
        
        pr, pp, ci_low, ci_high = bootstrap_correlation(x_valid, y_valid, 'pearson', n_bootstrap)
        sr, sp, _, _ = bootstrap_correlation(x_valid, y_valid, 'spearman', n_bootstrap)
        
        results[name] = {
            'pearson_r': float(pr),
            'pearson_p': float(pp),
            'spearman_r': float(sr),
            'spearman_p': float(sp),
            'ci_95': [float(ci_low), float(ci_high)],
            'bootstrap_samples': n_bootstrap,
            'n_valid': int(valid_mask.sum())
        }
    
    # Subset analysis for agentlans
    if dataset_name == 'agentlans_readability':
        results['subset_analysis'] = compute_subset_analysis(dataset, comp_gzip_arr, n_bootstrap)
    
    return {
        'dataset_name': dataset_name,
        'n_examples': n,
        'correlations': results,
        'mean_compression_gzip': float(np.nanmean(comp_gzip_arr)),
        'std_compression_gzip': float(np.nanstd(comp_gzip_arr)),
    }


def process_wikilarge(dataset: Dict) -> Dict[str, Any]:
    """
    Process Wikilarge dataset with paired complex/simple texts.
    """
    logger.info("Processing Wikilarge (paired analysis)")
    
    examples = dataset['examples']
    n = len(examples)
    
    complex_texts = []
    simple_texts = []
    labels = []
    
    for ex in examples:
        complex_text = ex.get('input', '')
        simple_text = ex.get('metadata_simple_version', '')
        label = float(ex.get('output', 1))
        
        complex_texts.append(complex_text)
        simple_texts.append(simple_text)
        labels.append(label)
    
    # Compute compression ratios
    comp_complex_gzip = [compression_ratio(t, 'gzip') for t in complex_texts]
    comp_simple_gzip = [compression_ratio(t, 'gzip') for t in simple_texts]
    
    comp_complex_lzma = [compression_ratio(t, 'lzma') for t in complex_texts]
    comp_simple_lzma = [compression_ratio(t, 'lzma') for t in simple_texts]
    
    # Paired t-test
    diff_gzip = np.array(comp_simple_gzip) - np.array(comp_complex_gzip)
    diff_lzma = np.array(comp_simple_lzma) - np.array(comp_complex_lzma)
    
    t_stat_gzip, p_val_gzip = stats.ttest_1samp(diff_gzip, 0)
    t_stat_lzma, p_val_lzma = stats.ttest_1samp(diff_lzma, 0)
    
    return {
        'dataset_name': 'wikilarge',
        'n_examples': n,
        'paired_ttest': {
            'gzip': {
                't_statistic': float(t_stat_gzip),
                'p_value': float(p_val_gzip),
                'mean_diff': float(np.mean(diff_gzip)),
                'std_diff': float(np.std(diff_gzip)),
            },
            'lzma': {
                't_statistic': float(t_stat_lzma),
                'p_value': float(p_val_lzma),
                'mean_diff': float(np.mean(diff_lzma)),
                'std_diff': float(np.std(diff_lzma)),
            }
        },
        'mean_compression_complex_gzip': float(np.mean(comp_complex_gzip)),
        'mean_compression_simple_gzip': float(np.mean(comp_simple_gzip)),
        'mean_compression_complex_lzma': float(np.mean(comp_complex_lzma)),
        'mean_compression_simple_lzma': float(np.mean(comp_simple_lzma)),
    }


def compute_subset_analysis(
    dataset: Dict,
    compression_arr: np.ndarray,
    n_bootstrap: int
) -> Dict:
    """
    Compute subset analysis for agentlans dataset by source.
    """
    examples = dataset['examples']
    
    arxiv_texts = []
    arxiv_scores = []
    fineweb_texts = []
    fineweb_scores = []
    
    for i, ex in enumerate(examples):
        source = ex.get('metadata_original_source', 'unknown')
        score = float(ex.get('metadata_grade', 0))
        
        if source == 'arxiv':
            arxiv_texts.append(i)
            arxiv_scores.append(score)
        elif source == 'fineweb-edu':
            fineweb_texts.append(i)
            fineweb_scores.append(score)
    
    results = {}
    
    for source_name, indices in [('arxiv', arxiv_texts), ('fineweb_edu', fineweb_texts)]:
        if len(indices) < 10:
            continue
        
        comp_subset = compression_arr[indices]
        scores_subset = np.array([arxiv_scores if source_name == 'arxiv' else fineweb_scores])
        
        valid_mask = ~np.isnan(comp_subset)
        if valid_mask.sum() < 10:
            continue
        
        x = comp_subset[valid_mask]
        y = scores_subset[0][valid_mask] if source_name == 'arxiv' else scores_subset[0][valid_mask]
        
        pr, pp, ci_low, ci_high = bootstrap_correlation(x, y, 'pearson', n_bootstrap)
        
        results[source_name] = {
            'n_examples': len(indices),
            'pearson_r': float(pr),
            'pearson_p': float(pp),
            'ci_95': [float(ci_low), float(ci_high)],
        }
    
    return results


# ============================================================================
# Regression Analysis
# ============================================================================

def regression_analysis(dataset: Dict, n_bootstrap: int = 1000) -> Dict[str, Any]:
    """
    Perform regression analysis to test complementarity of compression ratio
    vs traditional readability formulas.
    """
    dataset_name = dataset['dataset']
    
    if dataset_name != 'commonlit_test':
        return {}
    
    texts, scores, _ = extract_examples(dataset)
    scores_arr = np.array(scores)
    
    # Compute features
    comp_gzip = []
    fre_scores = []
    fkgl_scores = []
    smog_scores = []
    ari_scores = []
    cli_scores = []
    
    for text in tqdm(texts[:500], desc="Computing regression features"):
        comp = compute_compression_ratios(text)
        comp_gzip.append(comp['gzip'])
        
        read = compute_readability_formulas(text)
        fre_scores.append(read['fre'])
        fkgl_scores.append(read['fkgl'])
        smog_scores.append(read['smog'])
        ari_scores.append(read['ari'])
        cli_scores.append(read['cli'])
    
    # Prepare data
    X_comp = np.array(comp_gzip).reshape(-1, 1)
    X_trad = np.column_stack([
        np.array(fre_scores), np.array(fkgl_scores), np.array(smog_scores),
        np.array(ari_scores), np.array(cli_scores)
    ])
    X_combined = np.column_stack([X_comp, X_trad])
    y = np.array(scores[:500])
    
    # Remove NaN rows
    valid_mask = ~(np.isnan(X_combined).any(axis=1) | np.isnan(y))
    X_comp_v = X_comp[valid_mask]
    X_trad_v = X_trad[valid_mask]
    X_comb_v = X_combined[valid_mask]
    y_v = y[valid_mask]
    
    if len(y_v) < 20:
        return {}
    
    try:
        # Model 1: compression only
        from sklearn.linear_model import LinearRegression
        from sklearn.metrics import r2_score
        
        model1 = LinearRegression()
        model1.fit(X_comp_v, y_v)
        y_pred1 = model1.predict(X_comp_v)
        r2_1 = r2_score(y_v, y_pred1)
        
        # Model 2: compression + traditional
        model2 = LinearRegression()
        model2.fit(X_comb_v, y_v)
        y_pred2 = model2.predict(X_comb_v)
        r2_2 = r2_score(y_v, y_pred2)
        
        # VIF for multicollinearity
        from statsmodels.stats.outliers_influence import variance_inflation_factor
        
        vif_values = {}
        for i in range(X_comb_v.shape[1]):
            try:
                vif = variance_inflation_factor(X_comb_v, i)
                vif_values[f'feature_{i}'] = float(vif)
            except:
                vif_values[f'feature_{i}'] = np.nan
        
        return {
            'model1_r2': float(r2_1),
            'model2_r2': float(r2_2),
            'r2_improvement': float(r2_2 - r2_1),
            'vif': vif_values,
            'n_valid': int(len(y_v)),
        }
    except Exception as e:
        logger.error(f"Regression failed: {e}")
        return {}


# ============================================================================
# Main
# ============================================================================

@logger.catch(reraise=True)
def main():
    """Main experiment function."""
    parser = argparse.ArgumentParser()
    parser.add_argument('--mini', action='store_true', help='Use mini dataset for testing')
    parser.add_argument('--max-examples', type=int, default=None, help='Max examples per dataset')
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("Compression-Based Readability Scoring Experiment")
    logger.info(f"CPUs: {NUM_CPUS}, RAM available: {AVAILABLE_RAM_GB:.1f}GB")
    logger.info("=" * 60)
    
    # Create logs directory
    Path("logs").mkdir(exist_ok=True)
    
    # Load data
    if args.mini:
        data_path = Path("mini_data_out.json")
    else:
        data_path = Path("full_data_out.json")
    
    if not data_path.exists():
        logger.error(f"Data file not found: {data_path}")
        raise FileNotFoundError(f"No data file found: {data_path}")
    
    logger.info(f"Loading data from {data_path}")
    datasets = load_dataset(str(data_path))
    logger.info(f"Loaded {len(datasets)} datasets")
    
    n_bootstrap = 1000
    
    # Process each dataset
    all_results = {}
    regression_results = {}
    
    for dataset in datasets:
        dataset_name = dataset['dataset']
        logger.info(f"\n{'='*40}")
        logger.info(f"Processing: {dataset_name}")
        logger.info(f"{'='*40}")
        
        # Limit examples if requested
        if args.max_examples:
            examples = dataset.get('examples', [])
            if len(examples) > args.max_examples:
                logger.info(f"Limiting to {args.max_examples} examples (from {len(examples)})")
                dataset = dict(dataset)
                dataset['examples'] = examples[:args.max_examples]
        
        try:
            result = process_dataset(dataset, n_bootstrap)
            all_results[dataset_name] = result
            
            # Regression analysis on CommonLit
            if dataset_name == 'commonlit_test':
                reg = regression_analysis(dataset, n_bootstrap)
                if reg:
                    regression_results[dataset_name] = reg
        
        except Exception as e:
            logger.error(f"Failed to process {dataset_name}: {e}")
            import traceback
            logger.error(traceback.format_exc())
            all_results[dataset_name] = {'error': str(e)}
        
        # Clean up memory
        gc.collect()
    
    # Hypothesis assessment
    hypothesis_supported = False
    effect_size = "none"
    
    if 'commonlit_test' in all_results:
        commonlit = all_results['commonlit_test']
        corr = commonlit.get('correlations', {})
        comp_gzip = corr.get('compression_gzip', {})
        r = comp_gzip.get('pearson_r', 0)
        
        if not (np.isnan(r) or r is None):
            abs_r = abs(r)
            if abs_r > 0.5:
                hypothesis_supported = True
                effect_size = "large"
            elif abs_r > 0.3:
                hypothesis_supported = True
                effect_size = "medium"
            elif abs_r > 0.1:
                effect_size = "small"
    
    # Compile output in the expected schema format
    # Need to re-process to get per-example predictions
    # For now, create output with summary statistics in metadata
    output_datasets = []
    
    for dataset in datasets:
        dataset_name = dataset['dataset']
        examples = dataset.get('examples', [])
        
        # Compute predictions for each example
        output_examples = []
        for ex in examples:
            text = ex.get('input', '')
            
            # Compute compression ratios (predictions)
            comp = compute_compression_ratios(text)
            predict_compression = comp['gzip']  # Use gzip as primary prediction
            
            output_ex = {
                'input': text,
                'output': ex.get('output', ''),
                'predict_compression': str(predict_compression),
                'predict_compression_gzip': str(comp['gzip']),
                'predict_compression_lzma': str(comp['lzma']),
                'predict_compression_bz2': str(comp['bz2']),
            }
            
            # Add metadata fields
            for k, v in ex.items():
                if k.startswith('metadata_') or k == 'metadata':
                    output_ex[k] = v
            
            output_examples.append(output_ex)
        
        # Add correlation results as dataset metadata
        dataset_entry = {
            'dataset': dataset_name,
            'examples': output_examples,
        }
        
        # Add correlations as metadata if available
        if dataset_name in all_results:
            dataset_entry['metadata_correlations'] = all_results[dataset_name].get('correlations', {})
        
        output_datasets.append(dataset_entry)
    
    output = {
        'datasets': output_datasets,
        'metadata_regression': regression_results,
        'metadata_bootstrap_samples': n_bootstrap,
        'metadata_hypothesis_supported': hypothesis_supported,
        'metadata_effect_size': effect_size,
        'metadata_summary': {
            'datasets_processed': len([k for k in all_results if 'error' not in all_results[k]]),
            'total_examples': sum(r.get('n_examples', 0) for r in all_results.values() if 'n_examples' in r),
        }
    }
    
    # Save output - replace NaN with None for JSON serialization
    output_path = Path("method_out.json")
    
    def clean_for_json(obj):
        """Replace NaN/Inf with None for JSON serialization."""
        if isinstance(obj, dict):
            return {k: clean_for_json(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [clean_for_json(v) for v in obj]
        elif isinstance(obj, float):
            if np.isnan(obj) or np.isinf(obj):
                return None
            return obj
        elif isinstance(obj, np.ndarray):
            return clean_for_json(obj.tolist())
        elif isinstance(obj, np.generic):
            val = obj.item()
            if isinstance(val, float) and (np.isnan(val) or np.isinf(val)):
                return None
            return val
        return obj
    
    cleaned_output = clean_for_json(output)
    output_path.write_text(json.dumps(cleaned_output, indent=2))
    logger.info(f"\nSaved results to {output_path}")
    
    # Print summary
    logger.info("\n" + "=" * 60)
    logger.info("SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Hypothesis supported: {hypothesis_supported}")
    logger.info(f"Effect size: {effect_size}")
    
    if 'commonlit_test' in all_results:
        corr = all_results['commonlit_test'].get('correlations', {})
        comp = corr.get('compression_gzip', {})
        r = comp.get('pearson_r', None)
        if r is not None and not np.isnan(r):
            logger.info(f"CommonLit compression-gzip Pearson r: {r:.3f}")
            ci = comp.get('ci_95', [0,0])
            logger.info(f"  95% CI: [{ci[0]:.3f}, {ci[1]:.3f}]")
        else:
            logger.info("CommonLit compression-gzip: No valid correlation computed")
    
    logger.info("Experiment completed successfully!")


if __name__ == "__main__":
    main()
