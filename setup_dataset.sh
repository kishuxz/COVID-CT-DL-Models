#!/bin/bash
# Kaggle Dataset Setup Script
# This script will download and prepare the COVID-19 CT Scans dataset

set -e

echo "=========================================="
echo "COVID-19 CT Scans Dataset Setup"
echo "=========================================="
echo ""

# Check if kaggle credentials exist
if [ ! -f ~/.kaggle/kaggle.json ]; then
    echo "❌ Kaggle credentials not found!"
    echo ""
    echo "Please follow these steps:"
    echo "1. Go to: https://www.kaggle.com/settings"
    echo "2. Scroll to 'API' section"
    echo "3. Click 'Create New API Token'"
    echo "4. Save the downloaded kaggle.json to ~/.kaggle/"
    echo ""
    echo "Then run this script again."
    exit 1
fi

# Set proper permissions
chmod 600 ~/.kaggle/kaggle.json
echo "✓ Kaggle credentials found and secured"

# Download dataset
echo ""
echo "Downloading COVID-19 CT Scans dataset..."
kaggle datasets download -d andrewmvd/covid19-ct-scans

# Extract dataset
echo ""
echo "Extracting dataset..."
unzip -q covid19-ct-scans.zip -d COVID-19_Lung_CT_Scans_unzip

# Clean up zip file
rm covid19-ct-scans.zip

# Verify structure
echo ""
echo "✓ Dataset structure:"
ls -lh COVID-19_Lung_CT_Scans_unzip/

echo ""
echo "=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo ""
echo "Dataset location: $(pwd)/COVID-19_Lung_CT_Scans_unzip"
echo ""
echo "You can now run the Jupyter notebook:"
echo "  jupyter notebook TENSORFLOW_CA4_E0120203_FIXED.ipynb"
echo ""
