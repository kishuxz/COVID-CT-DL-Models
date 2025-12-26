#!/usr/bin/env python3
"""
Update notebook paths to point to the correct dataset location.
"""

import json

# Read the notebook
with open('TENSORFLOW_CA4_E0120203_FIXED.ipynb', 'r') as f:
    notebook = json.load(f)

# Find and update the data paths cell
updated = False
for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = ''.join(cell['source'])
        if 'train_path' in source and 'COVID-19_Lung_CT_Scans_unzip' in source:
            # Update the paths
            cell['source'] = [
                "# For Google Colab (uncomment and modify as needed)\n",
                "# train_path = \"/content/drive/MyDrive/TensorFlow/COVID-19_Lung_CT_Scans_unzip/train\"\n",
                "# valid_path = \"/content/drive/MyDrive/TensorFlow/COVID-19_Lung_CT_Scans_unzip/valid\"\n",
                "# test_path = \"/content/drive/MyDrive/TensorFlow/COVID-19_Lung_CT_Scans_unzip/test\"\n",
                "\n",
                "# For Local - Updated to use preprocessed dataset\n",
                "train_path = \"./dataset/train\"\n",
                "valid_path = \"./dataset/valid\"\n",
                "test_path = \"./dataset/test\""
            ]
            updated = True
            break

if updated:
    # Write back the notebook
    with open('TENSORFLOW_CA4_E0120203_FIXED.ipynb', 'w') as f:
        json.dump(notebook, f, indent=1)
    print("✅ Notebook paths updated successfully!")
    print("\nUpdated paths to:")
    print("  train_path = \"./dataset/train\"")
    print("  valid_path = \"./dataset/valid\"")
    print("  test_path = \"./dataset/test\"")
    print("\nYou can now run all cells in the notebook!")
else:
    print("⚠️  Could not find the data paths cell to update.")
    print("Please manually update the paths in the notebook.")
