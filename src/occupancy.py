"""Fotoğrafı bir kez işle, yöntem ve eşik değişince kararları yenile."""
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from . import vision

DATA = Path(__file__).resolve().parents[1] / "data"
METHODS = {"difference": "Arka plan farkı", "edge": "Kenar", "hybrid": "Birleşik"}


def predict(scores, method, threshold):
    if method not in METHODS or not 0 <= threshold <= 1:
        raise ValueError("Yöntem veya eşik geçersiz.")
    return {key: int(values[method] >= threshold) for key, values in scores.items()}


@dataclass
class Frame:
    path: Path
    original: np.ndarray
    warp: np.ndarray
    masks: dict
    scores: dict
    direction: str

    def result(self, method, threshold):
        labels = predict(self.scores, method, threshold)
        return labels, vision.annotate(self.warp, labels)


class Analyzer:
    def __init__(self, data=DATA):
        def load(name):
            return (data / name).read_text(encoding="utf-8")

        config = json.loads(load("config.json"))
        self.thresholds = config["thresholds"]
        self.selected = config["selected"]
        self.corners = json.loads(load("calibration.json"))
        self.directions = json.loads(load("orientation.json"))
        self.raw = (data / "raw").resolve()
        self.reference = self.align(self.raw / config["reference"])[1]

    def align(self, path):
        image = vision.read_image(path)
        # Harici bir dosya aynı adı taşısa bile kayıtlı köşeleri kullanma.
        name = path.name if path.parent == self.raw else None
        warp, _, direction = vision.rectify(
            image, self.corners.get(name), self.directions.get(name, "auto"))
        return image, warp, direction

    def analyze(self, filename):
        path = Path(filename).resolve()
        original, warp, direction = self.align(path)
        scores, masks, _ = vision.features(warp, self.reference)
        return Frame(path, original, warp, masks, scores, direction)
