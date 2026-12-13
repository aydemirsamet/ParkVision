"""Masaüstü uygulaması, tek fotoğraf analizi veya toplu değerlendirme."""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="ParkVision otopark analizi")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--image", type=Path, help="Tek fotoğrafı komut satırında işle")
    mode.add_argument("--evaluate", action="store_true", help="Deney raporlarını oluştur")
    parser.add_argument("--method", choices=("difference", "edge", "hybrid"))
    parser.add_argument("--output", type=Path, help="İşaretli PNG veya JPG dosyası")
    args = parser.parse_args()
    if not args.image and (args.method or args.output):
        parser.error("--method ve --output için --image gerekli.")
    if args.evaluate:
        from src.evaluation import evaluate
        for row in evaluate():
            print(row["split"], row["method"], f"F1={row['f1']:.4f}", f"MAE={row['mae']:.4f}")
    elif args.image:
        import cv2
        from src.occupancy import Analyzer, DATA
        from src.vision import write_image
        if args.output and (args.output.resolve() == args.image.resolve() or
                            args.output.suffix.lower() not in (".png", ".jpg", ".jpeg")):
            parser.error("Çıktı için kaynak dosyadan farklı bir PNG veya JPG yolu seçin.")
        if args.output and args.output.resolve().is_relative_to(DATA):
            parser.error("Çıktıyı veri setinin dışında bir klasöre kaydedin.")
        try:
            analyzer = Analyzer()
            frame = analyzer.analyze(args.image)
        except (ValueError, OSError, cv2.error) as exc:
            parser.error(str(exc))
        method = args.method or analyzer.selected
        decisions, image = frame.result(method, analyzer.thresholds[method])
        print(method, " ".join(f"{key}={v}" for key, v in decisions.items()))
        if args.output:
            write_image(args.output, image)
    else:
        from src.gui import run
        run()


if __name__ == "__main__":
    main()
