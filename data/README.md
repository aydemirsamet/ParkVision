# ParkVision veri seti

Fiziksel otopark maketinde çekilen 101 kaynak JPG: DSC_9341.JPG–DSC_9441.JPG. Altı park alanı (P1–P6) için boş (0) ve dolu (1) etiketleri kullanılır.

## Dosya yapısı

- `data/raw/`: uzun kenarı en fazla 1500 piksel, JPEG kalite 92 olan çalışma kopyaları.
- `data/raw_original/`: yerel orijinal fotoğraflar; Git dışında tutulabilir.
- `data/sample/`: küçük çalıştırılabilir örnekler.
- `data/labels.csv`: 101 fotoğrafın P1–P6 etiketleri.
- `data/calibration.json`: iki boş referans görüntüsünün köşeleri.
- `data/orientation.json`: görüntü yönleri.
- `data/config.json`: geliştirme kümesinden seçilmiş eşikler.
- `data/manifest.csv`: kaynak ve çalışma dosyalarının SHA-256 kayıtları (yükleme bekliyor).

Orijinallerden çalışma kopyası üretmek için:

```sh
python tools/resize.py data/raw_original data/raw
```

## Etiketler ve ayrım

Başlık sağda iken P1–P3 sağda, P4–P6 soldadır. İki park alanını kullanılamaz hale getiren araç her iki alan için dolu kabul edilir. Aynı doluluk düzeninin görüntüleri farklı kümelere dağıtılmaz: 72 geliştirme, 29 test fotoğrafı. Referans DSC_9346.JPG geliştirme kümesindedir.

Fotoğrafların yüklenmesi, bağımsız öğrenci etiket kontrolü ve farklı çekim koşullarının doğrulanması beklenmektedir.
