import streamlit as st
import tensorflow as tf
import cv2
from PIL import Image, ImageOps
import numpy as np

@st.cache_resource
def load_model():
    model = tf.keras.models.load_model('xray.h5')
    return model

with st.spinner('Model is being loaded..'):
    model = load_model()

st.write("""
         # COVID-19 Detection from CT Scans
         Upload a CT scan image to detect COVID-19
         """)

file = st.file_uploader("Please upload a CT scan file", type=["jpg", "png", "jpeg"])

def import_and_predict(image_data, model):
    size = (64, 64)
    image = ImageOps.fit(image_data, size, Image.Resampling.LANCZOS)
    image = np.asarray(image)
    img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    img_reshape = img[np.newaxis, ...]
    img_reshape = img_reshape / 255.0
    prediction = model.predict(img_reshape)
    return prediction

if file is None:
    st.text("Please upload an image file")
else:
    image = Image.open(file)
    st.image(image, use_column_width=True)
    predictions = import_and_predict(image, model)

    class_names = ['COVID-19', 'Non-COVID-19']
    result = 0 if predictions[0][0] < 0.5 else 1
    confidence = (1 - predictions[0][0]) * 100 if result == 0 else predictions[0][0] * 100

    st.write(f"### Prediction: {class_names[result]}")
    st.write(f"### Confidence: {confidence:.2f}%")
