"""İkili maskeler üzerinde açma, kapama ve kenar genişletme."""
import cv2
import numpy as np


def morphology(mask):
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    return cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)


def combine(color, difference, edges, brighter):
    # Yalnız parlaklığı azalan pikseller için yakın bir kenar da ara.
    nearby = cv2.dilate(edges, np.ones((15, 15), np.uint8))
    occupied = (color > 0) | brighter | ((difference > 0) & (nearby > 0))
    return morphology(occupied.astype(np.uint8) * 255)
