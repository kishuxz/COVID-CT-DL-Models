# Visualization Guide - Which Cells Produce Images

Your notebook has ALL the visualization code already! Here's what each section produces:

## 📊 Visualization Map

### 1. **Training Dataset Visualization** (Cell ~7)
**Code:**
```python
# visualizing few images from training dataset
plt.figure(figsize=(15,15))
data = next(train_batches)
```

**Produces:** 6x2 grid showing 12 CT scan samples from training data
- Labels: "Covid 19" or "NoNCovid 19"
- Shows what your training data looks like

---

### 2. **Model Summary** (Cell ~9)
**Produces:** Text output showing CNN architecture
- 694,081 total parameters
- Layer-by-layer breakdown

---

### 3. **Training Progress** (Cell ~10)
**Produces:** Live training metrics for 5 epochs
- Loss and accuracy per epoch
- Validation metrics
- Progress bars

---

### 4. **Test Dataset Predictions** (Cell ~16)
**Code:**
```python
# visualizing few images from training dataset
plt.figure(figsize=(15,15))
data = next(test_batches)
imag = data[0]
label = predictions
```

**Produces:** 6x2 grid with model predictions on test images
- Shows predicted labels
- Visual confirmation of model performance

---

### 5. **Individual Predictions** (Cells 17 & 21)
**Code:**
```python
xtest_image = image.load_img(...)
results = model.predict(xtest_image)
plt.imshow(imggg)
print("Prediction Of Our Model : ", prediction)
```

**Produces:** Single CT scan image with prediction text
- Shows individual test case
- Prediction: COVID-19 or Non-COVID-19
- Confidence score

---

### 6. **Confusion Matrix Heatmap** (Cell ~20)
**Code:**
```python
cm = confusion_matrix(y_true=test_batches.classes, y_pred=predictions)
ax = sns.heatmap(cm, annot=True, ...)
```

**Produces:** Blue heatmap showing:
- True Positives/Negatives
- False Positives/Negatives
- Model accuracy breakdown

---

### 7. **GAN Training Data** (Cell ~44)
**Code:**
```python
plt.figure(figsize=(10, 10))
for images in train_ds.take(1):
    for i in range(9):
        ax = plt.subplot(3, 3, i + 1)
        plt.imshow(images[i].numpy().astype("uint8"))
```

**Produces:** 3x3 grid of CT scans for GAN training
- Shows input data for synthetic image generation

---

### 8. **GAN Generated Images** (Cell ~68)
**Produces:** 4x4 grid of synthetic CT scans
- Shows AI-generated medical images
- Quality improves over epochs

---

## ✅ How to Get All These Visualizations

1. **Restart kernel** (important after matplotlib fix)
2. **Run cells sequentially** starting from Cell 1
3. **Wait for each visualization** - they'll appear automatically!

### Cells that produce images:
- **Cell 7**: Training samples (12 images)
- **Cell 10**: Training progress output
- **Cell 16**: Test predictions (12 images)
- **Cell 17**: Individual prediction #1
- **Cell 20**: Confusion matrix heatmap
- **Cell 21**: Individual prediction #2
- **Cell 44**: GAN training data (9 images)
- **Cell 68**: GAN generated images (16 images)

## 🎯 Quick Start

```bash
1. Close notebook
2. Reopen notebook
3. Click "Restart Kernel"
4. Click "Run All" or run cells 1-21 sequentially
5. Watch the beautiful visualizations appear! 📊
```

All visualization code is already in your notebook - just run it and the images will display!
