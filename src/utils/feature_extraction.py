import numpy as np

def extract_stats(img):
    return np.mean(img), np.median(img), np.var(img)
