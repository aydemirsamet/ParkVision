"""Proje kökünden python -m tools.verify ile çalıştırılır."""
import csv
import hashlib
import json
from pathlib import Path

import cv2
from src import vision

DATA = Path("data")
OUT = Path("results/samet")


def table(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    index = {r["filename"]: r for r in rows}
    if len(index) != len(rows):
        raise ValueError(f"Tekrarlanan kayıt: {name}")
    return index


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf8"))


def check_files():
    labels = table("labels.csv")
    checks = table("etiket_kontrol.csv")
    manifest = table("manifest.csv")
    corners, directions = load("calibration.json"), load("orientation.json")
    expected = {f"DSC_{i}.JPG" for i in range(9341, 9442)}
    for source in (labels, checks, manifest, directions,
                   {p.name for p in (DATA / "raw").glob("*.JPG")}):
        if set(source) != expected:
            raise ValueError(sorted(expected.symmetric_difference(source)))
    if not set(corners) <= expected:
        raise ValueError("Bilinmeyen kalibrasyon kaydı")
    splits = {}
    for name, row in labels.items():
        data = (DATA / "raw" / name).read_bytes()
        record = manifest[name]
        if (len(data) != int(record["package_bytes"]) or
                hashlib.sha256(data).hexdigest() != record["package_sha256"]):
            raise ValueError(f"Manifest uyuşmuyor: {name}")
        layout = "".join(row[k] for k in vision.SLOTS)
        if (len(layout) != 6 or set(layout) - set("01") or
                layout != row["layout"] or layout != checks[name]["layout"] or
                row["orientation"] != directions[name] or directions[name] not in ("left", "right") or
                row["split"] not in ("dev", "test") or
                splits.setdefault(layout, row["split"]) != row["split"]):
            raise ValueError(f"Etiket, yön veya küme hatası: {name}")
    return labels, corners, directions


def main():
    labels, corners, directions = check_files()
    config = load("config.json")
    ref = config["reference"]
    if labels[ref]["split"] != "dev" or labels[ref]["layout"] != "000000":
        raise ValueError("Referans geliştirme kümesinden boş bir kare olmalı")

    def warp(name):
        image = vision.read_image(DATA / "raw" / name)
        return vision.rectify(image, corners.get(name), directions[name])[0]

    reference = warp(ref)
    rows = []
    examples = set()
    for name, row in sorted(labels.items()):
        image = warp(name)
        scores, masks, _ = vision.features(image, reference)
        for method, threshold in config["thresholds"].items():
            prediction = vision.predict(scores, method, threshold)
            actual = row["layout"]
            result = "".join(str(prediction[k]) for k in vision.SLOTS)
            errors = [k for k in vision.SLOTS if prediction[k] != int(row[k])]
            rows.append([name, row["split"], method, actual, result, " ".join(errors),
                         abs(result.count("1") - actual.count("1"))])
            category = "hata" if errors else "dogru"
            if (row["split"] == "test" and method == "hybrid" and
                    category not in examples and "1" in actual):
                examples.add(category)
                folder = OUT / category
                vision.write_image(folder / name, vision.annotate(image, prediction))
                for key in ("gray", "difference", "edges", "hybrid"):
                    vision.write_image(folder / (key + ".png"), cv2.convertScaleAbs(masks[key]))
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "kararlar.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["dosya", "kume", "yontem", "etiket", "tahmin", "hatali_alan", "mutlak_sayi_hatasi"])
        writer.writerows(rows)
    for split in ("dev", "test"):
        for method in config["thresholds"]:
            group = [r for r in rows if r[1:3] == [split, method]]
            pairs = [a+b for r in group for a,b in zip(r[3], r[4])]
            tp, tn, fp, fn = [pairs.count(x) for x in ("11","00","01","10")]
            slot_f1 = []
            for i in range(6):
                counts = [r[3][i] + r[4][i] for r in group]
                hit = 2 * counts.count("11")
                total = hit + counts.count("10") + counts.count("01")
                slot_f1.append(hit / total if total else 0)
            print(split, method, len(group), tp, tn, fp, fn,
                  f"macro_F1={sum(slot_f1)/6:.4f}", f"micro_F1={2*tp/(2*tp+fp+fn):.4f}", f"MAE={sum(r[-1] for r in group)/len(group):.4f}")


if __name__ == "__main__":
    main()
