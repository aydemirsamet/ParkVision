# ParkVision veri seti

Fiziksel otopark maketinden elde edilen 101 JPG fotoğrafı (DSC_9341.JPG–DSC_9441.JPG). Her görüntü P1–P6 olmak üzere altı park alanı için 0 (boş) veya 1 (dolu) etiketi içerir.

| Veri | Sayı |
|---|---:|
| Fotoğraf | 101 |
| Park alanı etiketi | 606 |
| Doluluk düzeni | 35 |
| Geliştirme fotoğrafı | 72 |
| Test fotoğrafı | 29 |

## Klasör ve dosya düzeni

- `raw/`: 100 çalışma kopyası (1500 × 994) ve özgün boyutunda DSC_9441.JPG (4928 × 3264).
- `raw_original/`: orijinal fotoğraflar için yerel klasör.
- [Örnek çıktılar](../results/samet/)
- `labels.csv`: park alanı etiketleri ve veri ayrımı.
- `calibration.json`: referans görüntülerin köşe koordinatları.
- `orientation.json`: görüntü yönleri.
- `config.json`: yöntem eşikleri ve referans görüntü.
- `manifest.csv`: kaynak ve çalışma kopyalarının dosya doğrulama kayıtları.

## Görüntü hazırlama

Depodaki dosyalar doğrudan kullanılabilir. Özgünlerden ayrıca kopya üretmek için ayrı bir hedef seçin. Yeniden kodlama dosya özetlerini değiştirebilir.

```sh
python tools/resize.py data/raw_original data/resized
```

## Etiketleme ve veri ayrımı

Başlık sağdayken P1–P3 sağda, P4–P6 soldadır. İki park alanının kullanımını engelleyen araç her iki alanı dolu hale getirir. Aynı doluluk düzenine ait fotoğraflar tek kümede tutulur. DSC_9346.JPG referans görüntüsüdür.

Çalıştırma için çalışma fotoğrafları `data/raw/` dizinine yerleştirilir. Dosya adları etiket tablosuyla aynı olmalıdır.
