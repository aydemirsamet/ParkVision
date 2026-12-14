"""Dijital gölge ve ışık değişiminde üç yöntemin kararlılığını ölçer.

Proje kökünden çalıştırılır:

    python -m tools.robustness

Her fotoğraf kayıtlı köşelerle hizalanır. Ardından hizalanmış görüntüye
aşağıdaki bozulmalar tek tek uygulanır ve üç yöntem kayıtlı eşiklerle
yeniden karar verir. Eşikler değiştirilmez; deney yalnızca ölçüm yapar.

Bu bozulmalar yönergedeki "ek deney" kapsamındadır; gerçek gölgeli
çekimlerin yerine geçmez.
"""
import csv
from pathlib import Path

import cv2
import numpy as np

from src.evaluation import metrics
from src.occupancy import Analyzer, DATA, METHODS, predict
from src.vision import SLOTS, features

OUT = Path("results/talha")
SLOT_KEYS = tuple(SLOTS)  # P1–P6, labels.csv "layout" sırası


def _scale(image, mask):
    """mask: 0–1 arası çarpan haritası (1 = değişmez)."""
    out = image.astype(np.float32) * mask[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)


def soft_mask(shape, polygon, strength, blur=41):
    """Çokgen içinde `strength` oranında karartan, kenarı yumuşak gölge maskesi.

    shape: (yükseklik, genişlik); polygon: 0–1 normalize köşeler;
    strength: 0 hiç karartma, 1 tamamen siyah.
    """
    h, w = shape
    hard = np.zeros((h, w), np.float32)
    pts = np.round(np.asarray(polygon, np.float32) * [w - 1, h - 1]).astype(np.int32)
    cv2.fillPoly(hard, [pts], 1.0)
    hard = cv2.GaussianBlur(hard, (blur, blur), 0)
    return 1.0 - strength * hard


def perturbations(shape):
    """Deneyde kullanılan koşullar: ad -> çarpan haritası."""
    h, w = shape
    ones = np.ones((h, w), np.float32)
    return {
        "orijinal": ones,
        "karanlik_%60": ones * 0.60,
        "parlak_%130": ones * 1.30,
        # Sağ sütunu (P1–P3) kapsayan, koridora taşan yumuşak gölge.
        "golge_sag_sutun": soft_mask(shape, [(.50, 0), (1, 0), (1, 1), (.50, 1)], .45),
        # Görüntüyü çapraz kesen bant: bir alanın yalnızca bir kısmı gölgede kalır.
        "golge_capraz_bant": soft_mask(shape, [(.15, 0), (.45, 0), (.85, 1), (.55, 1)], .50),
        # Tek park yerine (P5 civarı) düşen küçük, koyu gölge lekesi.
        "golge_tek_alan": soft_mask(shape, [(.05, .35), (.40, .35), (.40, .65), (.05, .65)], .55),
    }


def run(out=OUT):
    analyzer = Analyzer()
    thresholds = analyzer.thresholds
    with (DATA / "labels.csv").open(encoding="utf-8-sig", newline="") as f:
        labels = list(csv.DictReader(f))

    pairs = {}      # (koşul, küme, yöntem) -> [(etiket, tahmin), ...]
    flips = {}      # (koşul, küme, yöntem) -> orijinale göre değişen karar sayısı
    example = None
    for row in labels:
        _, warp, _ = analyzer.align(analyzer.raw / row["filename"])
        conditions = perturbations(warp.shape[:2])
        base = None
        for name, mask in conditions.items():
            image = warp if name == "orijinal" else _scale(warp, mask)
            scores = features(image, analyzer.reference)[0]
            for method in METHODS:
                decision = predict(scores, method, thresholds[method])
                key = (name, row["split"], method)
                pairs.setdefault(key, []).append(
                    (row["layout"], "".join(str(decision[s]) for s in SLOT_KEYS)))
                if name == "orijinal":
                    base = base or {}
                    base[method] = decision
                else:
                    changed = sum(decision[s] != base[method][s] for s in SLOT_KEYS)
                    flips[key] = flips.get(key, 0) + changed
            if row["filename"] == "DSC_9405.JPG" and name == "golge_capraz_bant":
                example = np.hstack([warp, image])

    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for (name, split, method), values in sorted(pairs.items()):
        m = metrics(values)
        rows.append({
            "condition": name, "split": split, "method": method,
            "frames": len(values), "tp": m["tp"], "tn": m["tn"], "fp": m["fp"], "fn": m["fn"],
            "f1": round(m["f1"], 6), "macro_f1": round(m["macro_f1"], 6),
            "mae": round(m["mae"], 6),
            "flipped": flips.get((name, split, method), 0),
        })
    with (out / "dayaniklilik.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    if example is not None:
        cv2.imwrite(str(out / "golge_ornegi.jpg"), example, [cv2.IMWRITE_JPEG_QUALITY, 85])
    return rows


if __name__ == "__main__":
    for r in run():
        print(f"{r['condition']:18} {r['split']:4} {r['method']:10} "
              f"F1={r['f1']:.4f} MAE={r['mae']:.4f} FP={r['fp']} FN={r['fn']} "
              f"degisen={r['flipped']}")
