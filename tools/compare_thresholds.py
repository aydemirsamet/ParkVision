"""Eşik taraması: yalnız geliştirme görüntüleri; config/test sonuçları değiştirilmez."""
import csv
from pathlib import Path

from src.evaluation import metrics
from src.occupancy import Analyzer, predict
from src.vision import SLOTS

GRIDS = {
    "difference": [0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.10, 0.12],
    "edge": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05],
    "hybrid": [0.05, 0.075, 0.10, 0.1125, 0.125, 0.1375, 0.15, 0.175, 0.20],
}


def main():
    analyzer = Analyzer()
    with (analyzer.raw.parent / "labels.csv").open(encoding="utf-8-sig", newline="") as file:
        dev = [r for r in csv.DictReader(file) if r["split"] == "dev"]
    if not dev:
        raise ValueError("Geliştirme verisi yok.")
    frames = [(r["layout"], analyzer.analyze(analyzer.raw / r["filename"]).scores) for r in dev]
    rows = []
    for method, candidates in GRIDS.items():
        for threshold in sorted(set(candidates + [analyzer.thresholds[method]])):
            pairs = []
            for actual, scores in frames:
                result = predict(scores, method, threshold)
                pairs.append((actual, "".join(str(result[k]) for k in SLOTS)))
            m = metrics(pairs)
            rows.append(dict(method=method, threshold=threshold,
                             current=int(threshold == analyzer.thresholds[method]),
                             **m))
        best = max((r for r in rows if r["method"] == method),
                   key=lambda r: (r["macro_f1"], -r["mae"], r["threshold"]))
        print(method, "en iyi aday:", best["threshold"], "makro F1:", best["macro_f1"])
    output = Path("results/esik_karsilastirmasi.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(output, "yazıldı; config ve test kümesi değiştirilmedi.")


if __name__ == "__main__":
    main()
