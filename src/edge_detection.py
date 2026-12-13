"""Boş otoparkta da görülen kenarları ele."""
import cv2
import numpy as np


def canny(gray, low=45, high=115):
    if not 0 <= low < high:
        raise ValueError("Canny alt eşiği üst eşikten küçük olmalı.")
    return cv2.Canny(gray, low, high)


def new_edges(current, reference):
    """Dört piksellik hizalama sapmasına izin ver."""
    if current.shape != reference.shape:
        raise ValueError("Kenar görüntülerinin boyutları eşleşmiyor.")
    fixed = cv2.dilate(reference, np.ones((9, 9), np.uint8))
    return cv2.bitwise_and(current, cv2.bitwise_not(fixed))
