# Lipidomics Data Analysis Pipeline

This repository contains scripts for processing and analyzing untargeted LC-MS lipidomics data using the LIPID MAPS database.

## Overview

The pipeline processes lipidomics data from positive and negative ion modes, annotates lipids using the LIPID MAPS database, and generates analysis-ready datasets for biomarker discovery.

## Scripts

### Core Annotation Scripts
- **`lipidomics_annotation_fast.py`** - Fast lipid annotation using text-based SDF parsing
- **`lipidomics_annotation.py`** - Original lipid annotation using RDKit (slower but more robust)

### Data Processing Scripts
- **`merge_lipidomics_with_annotations.py`** - Combines raw intensity data with lipid annotations
- **`generate_final_merged_lipidomics.py`** - Creates final analysis-ready dataset with lipid categories
- **`combine_lipidomics_modes.py`** - Combines positive and negative mode data
- **`generate_categorized_lipidomics.py`** - Assigns lipid classes and subclasses
- **`generate_lipid_class_subclass.py`** - Generates lipid classification data

### Data Extraction Scripts
- **`extract_biomarker_intensities.py`** - Extracts intensity data for potential biomarkers
- **`extract_gene_symbols.py`** - Extracts gene symbols from text files

### Data Cleaning Scripts
- **`clean_cbd_bioactivity.py`** - Cleans CBD bioactivity data
- **`fill_hmdb_ids.py`** - Fills missing HMDB IDs using PubChem lookups

## Workflow

1. **Annotation**: Use `lipidomics_annotation_fast.py` to annotate raw lipidomics data
2. **Merging**: Use `merge_lipidomics_with_annotations.py` to combine annotations with intensity data
3. **Categorization**: Use `generate_categorized_lipidomics.py` to assign lipid classes
4. **Final Dataset**: Use `generate_final_merged_lipidomics.py` to create analysis-ready dataset

## Requirements

- Python 3.7+
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- scipy
- requests
- tqdm

## Installation

```bash
git clone [repository-url]
cd LipidomicsProject
pip install -r requirements.txt
```

## Usage

### Basic Annotation Pipeline
```bash
python lipidomics_annotation_fast.py
```

### Complete Data Processing
```bash
python merge_lipidomics_with_annotations.py
python generate_categorized_lipidomics.py
python generate_final_merged_lipidomics.py
```

## Input Files

- `structures.sdf` - LIPID MAPS database file
- `ST003196Positive.csv` - Positive mode lipidomics data
- `ST003196Negative.csv` - Negative mode lipidomics data

## Output Files

- `ST003196Positive_annotations.csv` - Annotated positive mode data
- `ST003196Negative_annotations.csv` - Annotated negative mode data
- `ST003196Final_Merged.csv` - Final analysis-ready dataset
- `ST003196_Categorized.csv` - Categorized lipid data

## Citation

If you use this pipeline in your research, please cite:
[Your paper citation here]

## License

[Your license information here] 