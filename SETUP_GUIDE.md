# Quick Setup Guide

## Step 1: Get Your Kaggle API Token

1. **Log in to Kaggle**: Go to https://www.kaggle.com/account/login (browser is already open)
2. **Navigate to Settings**: Once logged in, go to https://www.kaggle.com/settings
3. **Create API Token**:
   - Scroll down to the "API" section
   - Click "Create New API Token"
   - This downloads `kaggle.json` to your Downloads folder

## Step 2: Set Up Credentials

Once you have the `kaggle.json` file, run this command:

```bash
mv ~/Downloads/kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json
```

## Step 3: Download the Dataset

Run the automated setup script:

```bash
cd /Users/kishorekumar/.gemini/antigravity/scratch/tensorflow_notebook_fix
./setup_dataset.sh
```

This will:
- Download the COVID-19 CT Scans dataset (~1GB)
- Extract it to `COVID-19_Lung_CT_Scans_unzip/`
- Verify the structure

## Alternative: Manual Download

If you prefer to download manually:

1. Go to: https://www.kaggle.com/datasets/andrewmvd/covid19-ct-scans
2. Click "Download" button
3. Save to `/Users/kishorekumar/.gemini/antigravity/scratch/tensorflow_notebook_fix/`
4. Extract: `unzip covid19-ct-scans.zip -d COVID-19_Lung_CT_Scans_unzip`

## Step 4: Run the Notebook

```bash
cd /Users/kishorekumar/.gemini/antigravity/scratch/tensorflow_notebook_fix
jupyter notebook TENSORFLOW_CA4_E0120203_FIXED.ipynb
```

---

**Dataset Info:**
- Size: ~1GB compressed
- Images: 8,339 CT scans
- Classes: COVID-19 vs Non-COVID-19
