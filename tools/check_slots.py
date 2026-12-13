"""Maketin beyaz çizgileriyle sabit park kutularını karşılaştırır."""
import csv
from itertools import combinations

import cv2
import numpy as np

from src import vision
from tools.verify import DATA, OUT, check_files

FOLDER = OUT / "koordinatlar"


def paper_group(index):
    # Çekim sırası 1'den başlıyor. Kesin geçiş fotoğrafı bilinmiyor.
    if index <= 60:
        return "A3"
    if index <= 70:
        return "belirsiz"
    return "A4_tahmini"


def dividers(warp):
    """Uzun ve yaklaşık yatay beyaz şeritlerin iki kenarını eşleştir."""
    gray = cv2.cvtColor(warp, cv2.COLOR_BGR2GRAY)
    segments = cv2.createLineSegmentDetector().detect(gray)[0]
    if segments is None:
        return []
    edges = []
    for segment in segments.reshape(-1, 2, 2):
        p, q = sorted(segment, key=lambda point: point[0])
        width, rise = q - p
        if 195 <= width <= 275 and abs(rise) <= 0.12 * width:
            edges.append(np.array([p, q]))

    stripes = []
    for a, b in combinations(edges, 2):
        if np.max(np.abs(a[:, 0] - b[:, 0])) > 16:
            continue
        gap = b[:, 1] - a[:, 1]
        if not (np.all((gap >= 2) & (gap <= 8)) or np.all((gap <= -2) & (gap >= -8))):
            continue
        line = (a + b) / 2
        x, y = np.rint(np.linspace(*line, 50)[3:-3]).astype(int).T
        if y.min() < 7 or y.max() >= gray.shape[0] - 7:
            continue
        # Araç üzerindeki koyu şeritleri ve tek taraflı geçişleri ele.
        background = np.maximum(gray[y - 7, x], gray[y + 7, x])
        if np.median(gray[y, x].astype(float) - background) >= 12:
            stripes.append(line)
    return stripes


def measure(box, stripes):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    def match(y):
        candidates = [line for line in stripes if line[0, 0] < cx < line[1, 0]
                      and abs(line[:, 1].mean() - y) < 60]
        return candidates[0] if len(candidates) == 1 else None

    upper, lower = match(y0), match(y1)
    if upper is None or lower is None:
        return None
    polygon = np.vstack([upper, lower[::-1]])
    if not cv2.isContourConvex(polygon):
        return None
    fixed = np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    area, _ = cv2.intersectConvexConvex(fixed, polygon)
    union = cv2.contourArea(fixed) + cv2.contourArea(polygon) - area
    dx, dy = polygon.mean(axis=0) - (cx, cy)
    return area / union, dx, dy


def draw(warp, stripes, scores):
    image = warp.copy()
    for line in stripes:
        cv2.line(image, *np.rint(line).astype(int), (210, 250, 25), 3, cv2.LINE_AA)
    for key, (x0, y0, x1, y1) in vision.SLOTS.items():
        cv2.rectangle(image, (x0, y0), (x1, y1), (0, 194, 255), 2)
        center = ((x0 + x1) // 2, (y0 + y1) // 2)
        cv2.drawMarker(image, center, (255, 255, 255), cv2.MARKER_CROSS, 16, 2)
        score = scores[key]
        label = key + (f"  {score[0]:.2f}" if score is not None else "  --")
        x = x0 - 112 if x0 > vision.W // 2 else x1 + 8
        y = center[1]
        cv2.rectangle(image, (x, y-14), (x+104, y+13), (38, 30, 20), -1)
        cv2.putText(image, label, (x+6, y+6), cv2.FONT_HERSHEY_SIMPLEX,
                    .56, (255, 255, 255), 1, cv2.LINE_AA)
    return image


def main():
    labels, corners, directions = check_files()
    FOLDER.mkdir(parents=True, exist_ok=True)
    rows = []
    for index, name in enumerate(sorted(labels), start=1):
        raw = vision.read_image(DATA / "raw" / name)
        warp, _, _ = vision.rectify(raw, corners.get(name), directions[name])
        stripes = dividers(warp)
        scores = {k: measure(box, stripes) for k, box in vision.SLOTS.items()}
        for key, score in scores.items():
            values = ("", "", "") if score is None else (
                f"{score[0]:.4f}", f"{score[1]:.2f}", f"{score[2]:.2f}")
            rows.append([name, index, paper_group(index), key, *values])
        if name in {"DSC_9346.JPG", "DSC_9347.JPG", "DSC_9355.JPG",
                    "DSC_9413.JPG", "DSC_9414.JPG", "DSC_9435.JPG"}:
            vision.write_image(FOLDER / name, draw(warp, stripes, scores))

    with (FOLDER / "olcum.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["dosya", "sira", "grup", "alan", "iou", "dx_px", "dy_px"])
        writer.writerows(rows)
    for group in ("A3", "belirsiz", "A4_tahmini"):
        subset = [r for r in rows if r[2] == group]
        scores = [float(r[4]) for r in subset if r[4]]
        median = f"{np.median(scores):.4f}" if scores else "-"
        print(group, f"{len(scores)}/{len(subset)} ölçüm, medyan IoU {median}")


if __name__ == "__main__":
    main()
