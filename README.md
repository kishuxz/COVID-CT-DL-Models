# COVID-19 Lung CT Scan Detection Using Deep Learning Models

Deep learning models for detecting COVID-19 from lung CT scan images using TensorFlow and Keras.

## 🎯 Project Overview

This project implements multiple deep learning approaches for COVID-19 detection from CT scans:

1. **Custom CNN** - 4-layer convolutional neural network
2. **ResNet50 Transfer Learning** - Pre-trained model fine-tuning
3. **GAN** - Generative Adversarial Network for synthetic data generation
4. **Streamlit Web App** - Interactive deployment interface

## 📊 Dataset

- **Total Images**: 19,685 CT scan images (512x512)
- **Classes**: COVID-19 (4,001) vs Non-COVID-19 (15,684)
- **Split**: 70% train / 15% validation / 15% test
- **Source**: Preprocessed CT scans from Kaggle

### Download Dataset

```bash
kaggle datasets download -d azaemon/preprocessed-ct-scans-for-covid19
python3 reorganize_dataset.py
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup Dataset

Run the automated setup script:
```bash
./setup_dataset.sh
```

Or manually organize with:
```bash
python3 reorganize_dataset.py
```

### 3. Run the Notebook

**Option A: VS Code**
```bash
code TENSORFLOW_CA4_E0120203_FIXED.ipynb
```

**Option B: Browser (Recommended for visualizations)**
```bash
jupyter notebook TENSORFLOW_CA4_E0120203_FIXED.ipynb
```

## 📈 Model Performance

### Custom CNN
- **Training Accuracy**: 99.47%
- **Validation Accuracy**: 81.00%
- **Test Accuracy**: 81.00%
- **Parameters**: 694,081

### ResNet50 Transfer Learning
- **Training Accuracy**: ~92-98%
- **Test Accuracy**: ~83%
- **Parameters**: 14M+ (pre-trained)

## 🏗️ Project Structure

```
.
├── TENSORFLOW_CA4_E0120203_FIXED.ipynb  # Main notebook
├── reorganize_dataset.py                 # Dataset preparation script
├── update_notebook_paths.py              # Path configuration helper
├── app.py                                # Streamlit web application
├── setup_dataset.sh                      # Automated setup script
├── DATASET_READY.md                      # Dataset setup guide
├── VISUALIZATION_GUIDE.md                # Image visualization reference
└── README.md                             # This file
```

## 🧠 Models Included

### 1. Custom CNN Architecture

```
Input (64x64x3)
├── Conv2D (32 filters) → MaxPool2D
├── Conv2D (64 filters) → MaxPool2D
├── Conv2D (128 filters) → MaxPool2D
├── Conv2D (256 filters) → MaxPool2D
├── Flatten
├── Dense (256) → Dropout(0.4)
├── Dense (128) → Dropout(0.4)
├── Dense (64) → Dropout(0.5)
├── Dense (32) → Dropout(0.2)
└── Dense (1, sigmoid)
```

### 2. ResNet50 Transfer Learning

- Base: Pre-trained ResNet50 (ImageNet weights)
- Custom head: Flatten → Dense(2048) → Dropout(0.2) → Dense(1)
- Input size: 224x224x3

### 3. GAN for Data Augmentation

- Generator: Noise(100) → Dense → Conv2DTranspose layers
- Discriminator: Conv2D layers → Binary classification
- Output: 128x128x3 synthetic CT scans

## 📱 Web Application

Launch the Streamlit app:

```bash
streamlit run app.py
```

Features:
- Upload CT scan images
- Real-time COVID-19 prediction
- Confidence score display
- Interactive interface

## 📋 Requirements

- Python 3.8+
- TensorFlow 2.20.0
- Keras
- NumPy
- Matplotlib
- OpenCV (cv2)
- scikit-learn
- Pillow
- Streamlit

## 🔧 Troubleshooting

### Images Not Displaying in Jupyter

**VS Code**: Restart kernel and use `%matplotlib widget`

**Browser**: Use traditional Jupyter interface
```bash
jupyter notebook TENSORFLOW_CA4_E0120203_FIXED.ipynb
```

### SSL Certificate Errors (ResNet50)

The notebook includes SSL workaround cells. Run them before downloading pre-trained weights.

### Dataset Path Issues

Update paths in the notebook:
```python
train_path = "./dataset/train"
valid_path = "./dataset/valid"
test_path = "./dataset/test"
```

## 📝 Documentation

- **[DATASET_READY.md](DATASET_READY.md)** - Complete dataset setup instructions
- **[VISUALIZATION_GUIDE.md](VISUALIZATION_GUIDE.md)** - Cell-by-cell visualization map
- **[IMAGE_FIX_README.md](IMAGE_FIX_README.md)** - Matplotlib display troubleshooting

## 🎓 Results

### Confusion Matrix (Custom CNN)

|              | Predicted COVID | Predicted Non-COVID |
|--------------|----------------|---------------------|
| **Actual COVID** | 40 (TP) | 10 (FN) |
| **Actual Non-COVID** | 9 (FP) | 41 (TN) |

- **Precision**: 81.63%
- **Recall**: 80.00%
- **F1-Score**: 80.81%

## 🙏 Acknowledgments

- Dataset: [Preprocessed CT Scans for COVID-19](https://www.kaggle.com/datasets/azaemon/preprocessed-ct-scans-for-covid19) on Kaggle
- Framework: TensorFlow & Keras
- Pre-trained models: ResNet50 (ImageNet)

## 📄 License

This project is for educational purposes. Please refer to the dataset license for usage restrictions.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## 📧 Contact

For questions or collaborations, please open an issue in this repository.

---

**Note**: This dataset is large (~4GB). Running the full pipeline requires GPU acceleration for reasonable training times. The dataset folder is excluded from this repository via `.gitignore`. Download separately using the instructions above.
