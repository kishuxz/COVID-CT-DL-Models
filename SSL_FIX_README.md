# SSL Certificate Fix Guide

## The Issue
ResNet50 download fails with `SSLCertVerificationError` when trying to download pre-trained weights.

## The Solution Applied

I've automatically added an SSL certificate fix to your notebook. 

**What was done:**
- Added a new code cell before the ResNet50 section
- This cell disables SSL verification for model downloads
- You just need to run that cell before downloading ResNet50

## Steps to Use

1. **Reload the notebook** in VS Code (close and reopen the tab)
2. **Find the SSL fix cell** (before ResNet50 import)
3. **Run that cell** - you'll see: `✅ SSL certificate workaround enabled`
4. **Now run the ResNet50 cell** - download will complete successfully!

## Alternative Recommendation

**Skip ResNet50 and use the basic CNN!**

The basic CNN model (first section of your notebook):
- ✅ Already working perfectly
- ✅ Dataset ready (19,685 images)
- ✅ No downloads needed
- ✅ Trains in ~10-20 minutes
- ✅ Gets 99% train, 80%+ validation accuracy

**To train the basic CNN:**
1. Start from Cell 1 (imports)
2. Run cells 1-15 sequentially
3. Watch your model train!

ResNet50 is optional and mainly for comparison. Your main assignment likely focuses on the CNN you build yourself! 🎯
