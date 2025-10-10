"""
Starter Streamlit app for AI Health Disease Prediction — X-ray Image Recognition
Generated from the project's sample code (Chapter 8). Edit to add actual model loading.
"""

import streamlit as st
from PIL import Image
import numpy as np
import cv2

st.set_page_config(page_title="AI Health Disease Prediction — X-ray Image Recognition", layout="wide")
st.title("AI Health Disease Prediction — X-ray Image Recognition")

uploaded_file = st.file_uploader("Choose an X-ray/CT image...", type=['jpg','jpeg','png'])
if uploaded_file is None:
    st.info("Upload an image to run preprocessing and a placeholder prediction.")
else:
    img = Image.open(uploaded_file).convert('RGB')
    st.image(img, caption='Uploaded Image', use_column_width=True)
    arr = np.array(img)
    resized = cv2.resize(arr, (300,300))
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    st.image(gray, caption='Preprocessed (grayscale, resized)', use_column_width=True, clamp=True)
    st.write("**Prediction (placeholder)**: integrate your CNN/SVM model here.")
