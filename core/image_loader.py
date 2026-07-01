import cv2
import numpy as np
from PIL import Image


def load_image_cv(path: str):
    """Charge une image OpenCV (BGR)"""
    img = cv2.imread(path)
    if img is None:
        raise ValueError(f"Impossible de charger l'image: {path}")
    return img


def cv_to_pil(img):
    """Convertit OpenCV (BGR) → PIL (RGB)"""
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return Image.fromarray(img)


def resize_keep_ratio(img, max_size=512):
    h, w = img.shape[:2]
    scale = min(max_size / w, max_size / h)
    return cv2.resize(img, (int(w * scale), int(h * scale)))