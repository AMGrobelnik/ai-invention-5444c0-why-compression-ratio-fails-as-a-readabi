#!/usr/bin/env python3
"""Standardize readability datasets to exp_sel_data_out.json schema."""

from loguru import logger
from pathlib import Path
import json
import sys
import random

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def standardize_agentlans_readability(data):
    """Convert agentlans/readability to standard schema."""
    examples = []
    for i, item in enumerate(data):
        if not item.get('text') or item.get('grade') is None:
            continue
        examples.append({
            "input": item['text'],
            "output": str(item['grade']),
            "metadata_source": "agentlans_readability",
            "metadata_grade": item['grade'],
            "metadata_original_source": item.get('source', ''),
            "metadata_row_index": i
        })
    return examples

@logger.catch(reraise=True)
def standardize_commonlit(data):
    """Convert CommonLit dataset to standard schema."""
    examples = []
    for i, item in enumerate(data):
        # Use Excerpt as text, BT_easiness as readability score
        text = item.get('Excerpt', '')
        # Try to get a readability score - prefer BT_easiness if available
        score = item.get('BT_easiness', None)
        if score is None:
            # Fall back to Flesch-Reading-Ease (higher = easier)
            score = item.get('Flesch-Reading-Ease', None)
        if not text or score is None:
            continue
        examples.append({
            "input": text,
            "output": str(score),
            "metadata_source": "commonlit",
            "metadata_readability_score": score,
            "metadata_author": item.get('Author', ''),
            "metadata_row_index": i
        })
    return examples

@logger.catch(reraise=True)
def standardize_onestop_english(data):
    """Convert OneStopEnglish to standard schema."""
    examples = []
    for i, item in enumerate(data):
        if not item.get('text') or item.get('label') is None:
            continue
        # label: 0=elementary, 1=intermediate, 2=advanced
        examples.append({
            "input": item['text'],
            "output": str(item['label']),
            "metadata_source": "onestop_english",
            "metadata_reading_level": item['label'],
            "metadata_row_index": i
        })
    return examples

@logger.catch(reraise=True)
def standardize_wikilarge(data):
    """Convert Wikilarge to standard schema - use Normal text with complexity label."""
    examples = []
    for i, item in enumerate(data):
        if not item.get('Normal') or not item.get('Simple'):
            continue
        # Use Normal as input, and create a binary label (0=complex, 1=simple)
        # For readability scoring validation, we can use the pair difference
        examples.append({
            "input": item['Normal'],
            "output": "1",  # Complex text
            "metadata_source": "wikilarge",
            "metadata_simple_version": item['Simple'],
            "metadata_complexity": "complex",
            "metadata_row_index": i
        })
    return examples

@logger.catch(reraise=True)
def main():
    # Load all datasets
    datasets_dir = Path("temp/datasets")
    
    all_datasets = []
    
    # 1. agentlans/readability
    logger.info("Standardizing agentlans/readability...")
    try:
        data = json.loads((datasets_dir / "agentlans_readability.json").read_text())
        examples = standardize_agentlans_readability(data)
        all_datasets.append({
            "dataset": "agentlans_readability",
            "examples": examples
        })
        logger.info(f"Added {len(examples)} examples from agentlans/readability")
    except Exception as e:
        logger.error(f"Failed to process agentlans/readability: {e}")
    
    # 2. CommonLit test
    logger.info("Standardizing CommonLit test...")
    try:
        data = json.loads((datasets_dir / "commonlit_test.json").read_text())
        examples = standardize_commonlit(data)
        all_datasets.append({
            "dataset": "commonlit_test",
            "examples": examples
        })
        logger.info(f"Added {len(examples)} examples from commonlit_test")
    except Exception as e:
        logger.error(f"Failed to process commonlit_test: {e}")
    
    # 3. OneStopEnglish
    logger.info("Standardizing OneStopEnglish...")
    try:
        data = json.loads((datasets_dir / "onestop_english.json").read_text())
        examples = standardize_onestop_english(data)
        all_datasets.append({
            "dataset": "onestop_english",
            "examples": examples
        })
        logger.info(f"Added {len(examples)} examples from onestop_english")
    except Exception as e:
        logger.error(f"Failed to process onestop_english: {e}")
    
    # 4. Wikilarge
    logger.info("Standardizing Wikilarge...")
    try:
        data = json.loads((datasets_dir / "wikilarge.json").read_text())
        examples = standardize_wikilarge(data)
        all_datasets.append({
            "dataset": "wikilarge",
            "examples": examples
        })
        logger.info(f"Added {len(examples)} examples from wikilarge")
    except Exception as e:
        logger.error(f"Failed to process wikilarge: {e}")
    
    # Save to full_data_out.json
    output = {"datasets": all_datasets}
    output_path = Path("full_data_out.json")
    output_path.write_text(json.dumps(output, indent=2))
    logger.info(f"Saved {len(all_datasets)} datasets to {output_path}")
    
    # Print summary
    total_examples = sum(len(d['examples']) for d in all_datasets)
    logger.info(f"Total examples: {total_examples}")

if __name__ == "__main__":
    main()
