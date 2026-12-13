"""Altı park alanının kararlarını ayrı ayrı ve toplu olarak değerlendir."""
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

import cv2

from .occupancy import Analyzer, METHODS, predict
from . import vision


def metrics(pairs):
    """Her ikili, gerçek ve tahmin edilen altı haneli doluluk dizileridir."""
    pairs = list(pairs)
    if not pairs or any(len(s) != 6 or set(s) - set("01") for pair in pairs for s in pair):
        raise ValueError("Her kare için P1–P6 sırasıyla altı ikili değer gerekli.")

    def ratio(a, b):
        return a / b if b else 0.0

    def f1(counts):
        hit = 2 * counts["11"]
        return ratio(hit, hit + counts["10"] + counts["01"])

    slots = [Counter(a[i] + b[i] for a, b in pairs) for i in range(6)]
    counts = sum(slots, Counter())
    tp, tn, fp, fn = (counts[k] for k in ("11", "00", "01", "10"))
    return dict(frames=len(pairs), tp=tp, tn=tn, fp=fp, fn=fn,
                accuracy=(tp + tn) / (6 * len(pairs)),
                precision=ratio(tp, tp + fp), recall=ratio(tp, tp + fn),
                f1=f1(counts), macro_f1=mean(map(f1, slots)),
                mae=mean(abs(a.count("1") - b.count("1")) for a, b in pairs))


def evaluate(folder=Path("results/talha")):
    from tools.verify import check_files
    from .charts import draw_charts

    labels, _, _ = check_files()
    analyzer = Analyzer()
    groups = defaultdict(list)
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "predictions.csv").open("w", encoding="utf8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["filename", "split", "method", "actual", "predicted", "errors"])
        for name, row in sorted(labels.items()):
            frame = analyzer.analyze(analyzer.raw / name)
            for method, threshold in analyzer.thresholds.items():
                decision = predict(frame.scores, method, threshold)
                result = "".join(str(decision[k]) for k in vision.SLOTS)
                actual = row["layout"]
                errors = " ".join(k for k in vision.SLOTS if decision[k] != int(row[k]))
                groups[row["split"], method].append((actual, result))
                writer.writerow([name, row["split"], method, actual, result, errors])
                if name in ("DSC_9405.JPG", "DSC_9435.JPG"):
                    target = folder / "examples" / f"{frame.path.stem}_{method}.jpg"
                    mask = frame.masks["edges" if method == "edge" else method]
                    visual = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
                    annotated = vision.annotate(frame.warp, decision)
                    vision.write_image(target, cv2.vconcat([annotated, visual]))

    rows = [dict(split=s, method=m, threshold=analyzer.thresholds[m],
                 **metrics(groups[s, m])) for s in ("dev", "test") for m in METHODS]
    with (folder / "metrics.csv").open("w", encoding="utf8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(v, 6) if isinstance(v, float) else v for k, v in row.items()})
    draw_charts(folder, {(r["split"], r["method"]): r for r in rows})
    return rows


if __name__ == "__main__":
    evaluate()
