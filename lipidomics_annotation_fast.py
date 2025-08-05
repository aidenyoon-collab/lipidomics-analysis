#!/usr/bin/env python3
"""
Fast Lipidomics Data Annotation Script

This script annotates untargeted LC-MS lipidomics data using the LIPID MAPS database.
It parses the SDF file as text to extract lipid information and matches m/z values from the data
to the closest exact mass in the database within a specified tolerance.

Author: Lipidomics Project
Date: 2024
"""

import pandas as pd
import numpy as np
import re
import sys
from typing import List, Dict, Tuple, Optional

def parse_sdf_file_fast(sdf_file: str) -> pd.DataFrame:
    """parse the LIPID MAPS SDF file as text - much faster than using RDKit"""
    print(f"Parsing SDF file (fast mode): {sdf_file}")
    
    lipid_data = []
    current_entry = {}
    
    with open(sdf_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # look for the property tags we want
        if line.startswith('> <LM_ID>'):
            i += 1
            if i < len(lines):
                current_entry['LM_ID'] = lines[i].strip()
        elif line.startswith('> <EXACT_MASS>'):
            i += 1
            if i < len(lines):
                current_entry['EXACT_MASS'] = lines[i].strip()
        elif line.startswith('> <MAIN_CLASS>'):
            i += 1
            if i < len(lines):
                current_entry['MAIN_CLASS'] = lines[i].strip()
        elif line.startswith('> <ABBREVIATION>'):
            i += 1
            if i < len(lines):
                current_entry['ABBREVIATION'] = lines[i].strip()
        elif line == '$$$$':
            # end of molecule, process this entry
            if (len(current_entry) == 4 and 
                current_entry.get('LM_ID') and 
                current_entry.get('EXACT_MASS') and 
                current_entry.get('MAIN_CLASS') and 
                current_entry.get('ABBREVIATION')):
                
                try:
                    exact_mass_float = float(current_entry['EXACT_MASS'])
                    lipid_data.append({
                        'LM_ID': current_entry['LM_ID'],
                        'EXACT_MASS': exact_mass_float,
                        'MAIN_CLASS': current_entry['MAIN_CLASS'],
                        'ABBREVIATION': current_entry['ABBREVIATION']
                    })
                except ValueError:
                    # skip entries with weird mass values
                    pass
            
            # reset for the next entry
            current_entry = {}
        
        i += 1
    
    df = pd.DataFrame(lipid_data)
    print(f"Extracted {len(df)} lipid entries from SDF file")
    return df

def extract_mz_from_headers(csv_file: str) -> List[Tuple[str, float]]:
    """grab the m/z values from the CSV column headers"""
    print(f"Extracting m/z values from: {csv_file}")
    
    # read just the header row
    df = pd.read_csv(csv_file, nrows=0)
    headers = df.columns.tolist()
    
    mz_rt_pairs = []
    
    for header in headers:
        # skip columns that aren't m/z values
        if header in ['Samples', 'group']:
            continue
            
        # parse the m/z_rt format (like "912.8162_15.28")
        if '_' in header:
            try:
                mz_part = header.split('_')[0]
                mz_value = float(mz_part)
                mz_rt_pairs.append((header, mz_value))
            except ValueError:
                print(f"Warning: Could not parse m/z from header: {header}")
                continue
    
    print(f"Extracted {len(mz_rt_pairs)} m/z values")
    return mz_rt_pairs

def find_closest_match(mz: float, lipid_db: pd.DataFrame, tolerance: float = 0.01) -> Optional[Dict]:
    """find the closest matching lipid in the database for a given m/z value"""
    # calculate how far off each mass is
    mass_diffs = np.abs(lipid_db['EXACT_MASS'] - mz)
    
    # find the closest one
    min_diff_idx = mass_diffs.idxmin()
    min_diff = mass_diffs[min_diff_idx]
    
    # check if it's close enough
    if min_diff <= tolerance:
        best_match = lipid_db.loc[min_diff_idx]
        return {
            'LIPID_ABBREVIATION': best_match['ABBREVIATION'],
            'LIPID_MAIN_CLASS': best_match['MAIN_CLASS'],
            'LIPID_LMID': best_match['LM_ID'],
            'MASS_DIFF': min_diff
        }
    else:
        return None

def annotate_data(csv_file: str, lipid_db: pd.DataFrame, tolerance: float = 0.01) -> pd.DataFrame:
    """annotate the lipidomics data with matches from the lipid database"""
    print(f"Annotating data from: {csv_file}")
    
    # grab the m/z values from the headers
    mz_rt_pairs = extract_mz_from_headers(csv_file)
    
    # create the annotation results
    annotations = []
    
    for mz_rt, mz in mz_rt_pairs:
        # find the best match
        match = find_closest_match(mz, lipid_db, tolerance)
        
        if match:
            annotations.append({
                'mz_rt': mz_rt,
                'mz': mz,
                'LIPID_ABBREVIATION': match['LIPID_ABBREVIATION'],
                'LIPID_MAIN_CLASS': match['LIPID_MAIN_CLASS'],
                'LIPID_LMID': match['LIPID_LMID'],
                'MASS_DIFF': match['MASS_DIFF']
            })
        else:
            # no match found
            annotations.append({
                'mz_rt': mz_rt,
                'mz': mz,
                'LIPID_ABBREVIATION': 'No match',
                'LIPID_MAIN_CLASS': 'No match',
                'LIPID_LMID': 'No match',
                'MASS_DIFF': np.nan
            })
    
    return pd.DataFrame(annotations)

def main():
    """main function to run the lipidomics annotation pipeline"""
    print("=== Fast Lipidomics Data Annotation Pipeline ===")
    
    # file paths
    sdf_file = "structures.sdf"
    positive_csv = "ST003196Positive.csv"
    negative_csv = "ST003196Negative.csv"
    
    # output file names
    positive_output = "ST003196Positive_annotations.csv"
    negative_output = "ST003196Negative_annotations.csv"
    
    # make sure all the input files exist
    for file_path in [sdf_file, positive_csv, negative_csv]:
        try:
            with open(file_path, 'r') as f:
                pass
        except FileNotFoundError:
            print(f"Error: File {file_path} not found!")
            sys.exit(1)
    
    # parse the SDF file (fast mode)
    print("\n1. Parsing LIPID MAPS SDF file (fast mode)...")
    lipid_db = parse_sdf_file_fast(sdf_file)
    
    if lipid_db.empty:
        print("Error: No valid lipid entries found in SDF file!")
        sys.exit(1)
    
    # annotate the positive mode data
    print("\n2. Annotating positive mode data...")
    positive_annotations = annotate_data(positive_csv, lipid_db)
    
    # annotate the negative mode data
    print("\n3. Annotating negative mode data...")
    negative_annotations = annotate_data(negative_csv, lipid_db)
    
    # save the results
    print("\n4. Saving annotation results...")
    positive_annotations.to_csv(positive_output, index=False)
    negative_annotations.to_csv(negative_output, index=False)
    
    # print a summary of what we found
    print("\n=== Annotation Summary ===")
    print(f"Positive mode annotations: {len(positive_annotations)} features")
    print(f"  - Matched: {len(positive_annotations[positive_annotations['LIPID_ABBREVIATION'] != 'No match'])}")
    print(f"  - No match: {len(positive_annotations[positive_annotations['LIPID_ABBREVIATION'] == 'No match'])}")
    
    print(f"Negative mode annotations: {len(negative_annotations)} features")
    print(f"  - Matched: {len(negative_annotations[negative_annotations['LIPID_ABBREVIATION'] != 'No match'])}")
    print(f"  - No match: {len(negative_annotations[negative_annotations['LIPID_ABBREVIATION'] == 'No match'])}")
    
    print(f"\nOutput files:")
    print(f"  - {positive_output}")
    print(f"  - {negative_output}")
    
    print("\nAnnotation pipeline completed successfully!")

if __name__ == "__main__":
    main()
