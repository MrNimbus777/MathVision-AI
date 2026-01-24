import cv2
import numpy as np
from os import scandir

# SRC: https://www.kaggle.com/datasets/xainano/handwrittenmathsymbols

def load_symbols(folder_path, label_value):
    images = []
    labels = []
    for entry in scandir(folder_path):
        if entry.is_file():
            img = cv2.imread(entry.path, cv2.IMREAD_GRAYSCALE)
            if img is not None:
                img = cv2.resize(img, (28, 28))
                img = cv2.bitwise_not(img) 
                images.append(img)
                labels.append(label_value)
    return np.array(images), np.array(labels)