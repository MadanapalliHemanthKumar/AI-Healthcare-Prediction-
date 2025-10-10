import cv2
import numpy as np

def preprocess(img_np, size=(48,48)):
    gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, size)
    return resized/255.0
