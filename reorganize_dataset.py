#!/usr/bin/env python3
"""
Reorganize CT scan dataset into train/valid/test structure for notebook.

Dataset structure:
- pCT: COVID-19 pneumonia cases
- NiCT + nCT: Non-COVID cases (combining non-infected and normal)

Output structure:
dataset/
  train/
    COVID/
    NonCOVID/
  valid/
    COVID/
    NonCOVID/
  test/
    COVID/
    NonCOVID/
"""

import os
import shutil
from pathlib import Path
import random
from collections import defaultdict

# Configuration
SOURCE_DIR = "preprocessed_covid19_data/Preprocessed CT scans"
OUTPUT_DIR = "dataset"
TRAIN_RATIO = 0.70
VALID_RATIO = 0.15
TEST_RATIO = 0.15
SEED = 42

# Set random seed for reproducibility
random.seed(SEED)

def create_directory_structure():
    """Create output directory structure."""
    splits = ['train', 'valid', 'test']
    classes = ['COVID', 'NonCOVID']
    
    for split in splits:
        for cls in classes:
            path = os.path.join(OUTPUT_DIR, split, cls)
            os.makedirs(path, exist_ok=True)
    
    print(f"✓ Created directory structure in {OUTPUT_DIR}/")

def collect_files():
    """Collect all image files and categorize them."""
    covid_files = []
    non_covid_files = []
    
    # pCT = COVID cases
    pct_dir = os.path.join(SOURCE_DIR, "pCT")
    if os.path.exists(pct_dir):
        covid_files = [os.path.join(pct_dir, f) for f in os.listdir(pct_dir) 
                      if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    # NiCT + nCT = Non-COVID cases
    for folder in ["NiCT", "nCT"]:
        folder_path = os.path.join(SOURCE_DIR, folder)
        if os.path.exists(folder_path):
            files = [os.path.join(folder_path, f) for f in os.listdir(folder_path)
                    if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            non_covid_files.extend(files)
    
    print(f"✓ Found {len(covid_files)} COVID images")
    print(f"✓ Found {len(non_covid_files)} Non-COVID images")
    
    return covid_files, non_covid_files

def split_files(files, train_ratio, valid_ratio):
    """Split files into train, valid, test sets."""
    random.shuffle(files)
    
    n_total = len(files)
    n_train = int(n_total * train_ratio)
    n_valid = int(n_total * valid_ratio)
    
    train_files = files[:n_train]
    valid_files = files[n_train:n_train + n_valid]
    test_files = files[n_train + n_valid:]
    
    return train_files, valid_files, test_files

def copy_files(files, destination_dir, class_name):
    """Copy files to destination directory."""
    count = 0
    for src_file in files:
        filename = os.path.basename(src_file)
        dst_file = os.path.join(destination_dir, filename)
        shutil.copy2(src_file, dst_file)
        count += 1
    return count

def main():
    print("=" * 60)
    print("CT Scan Dataset Reorganization")
    print("=" * 60)
    print()
    
    # Create directory structure
    create_directory_structure()
    print()
    
    # Collect files
    covid_files, non_covid_files = collect_files()
    print()
    
    # Split COVID files
    print("Splitting COVID files...")
    covid_train, covid_valid, covid_test = split_files(
        covid_files, TRAIN_RATIO, VALID_RATIO
    )
    
    # Split Non-COVID files
    print("Splitting Non-COVID files...")
    noncovid_train, noncovid_valid, noncovid_test = split_files(
        non_covid_files, TRAIN_RATIO, VALID_RATIO
    )
    print()
    
    # Copy files
    stats = defaultdict(lambda: defaultdict(int))
    
    print("Copying files to train/valid/test directories...")
    stats['train']['COVID'] = copy_files(
        covid_train, 
        os.path.join(OUTPUT_DIR, 'train', 'COVID'),
        'COVID'
    )
    stats['train']['NonCOVID'] = copy_files(
        noncovid_train,
        os.path.join(OUTPUT_DIR, 'train', 'NonCOVID'),
        'NonCOVID'
    )
    
    stats['valid']['COVID'] = copy_files(
        covid_valid,
        os.path.join(OUTPUT_DIR, 'valid', 'COVID'),
        'COVID'
    )
    stats['valid']['NonCOVID'] = copy_files(
        noncovid_valid,
        os.path.join(OUTPUT_DIR, 'valid', 'NonCOVID'),
        'NonCOVID'
    )
    
    stats['test']['COVID'] = copy_files(
        covid_test,
        os.path.join(OUTPUT_DIR, 'test', 'COVID'),
        'COVID'
    )
    stats['test']['NonCOVID'] = copy_files(
        noncovid_test,
        os.path.join(OUTPUT_DIR, 'test', 'NonCOVID'),
        'NonCOVID'
    )
    
    print()
    print("=" * 60)
    print("✅ Dataset Reorganization Complete!")
    print("=" * 60)
    print()
    print("Dataset Statistics:")
    print("-" * 60)
    for split in ['train', 'valid', 'test']:
        covid_count = stats[split]['COVID']
        noncovid_count = stats[split]['NonCOVID']
        total = covid_count + noncovid_count
        print(f"{split.upper():8} - COVID: {covid_count:5,} | NonCOVID: {noncovid_count:5,} | Total: {total:5,}")
    
    print("-" * 60)
    total_covid = sum(stats[s]['COVID'] for s in ['train', 'valid', 'test'])
    total_noncovid = sum(stats[s]['NonCOVID'] for s in ['train', 'valid', 'test'])
    grand_total = total_covid + total_noncovid
    print(f"{'TOTAL':8} - COVID: {total_covid:5,} | NonCOVID: {total_noncovid:5,} | Total: {grand_total:5,}")
    print("=" * 60)
    print()
    print(f"Dataset ready at: {os.path.abspath(OUTPUT_DIR)}/")
    print()
    print("Next steps:")
    print("1. Update notebook paths to point to './dataset/'")
    print("2. Run the notebook to train the model!")

if __name__ == "__main__":
    main()
