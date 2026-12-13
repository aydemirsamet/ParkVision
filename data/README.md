# ParkVision fotoğrafları ve etiketleri

Maket üzerinde 35 farklı doluluk düzeni oluşturduk. Aynı düzenin farklı açılardan çekilmiş fotoğraflarını aynı kümede tuttuk. Böylece geliştirme aşamasında gördüğümüz bir düzen test kümesine tekrar girmedi.

| Veri | Sayı |
|---|---:|
| Fotoğraf | 101 |
| Park alanı etiketi | 606 |
| Doluluk düzeni | 35 |
| Geliştirme fotoğrafı | 72 |
| Test fotoğrafı | 29 |

## Etiketler nasıl okunur?

PARKVISION yazısı sağdayken sağ sütundaki yerleri yukarıdan aşağıya P1, P2, P3 olarak numaralandırdık. Solda aynı sırayla P4, P5, P6 var. Boş yerleri `0`, dolu yerleri `1` ile gösterdik. Bir araç iki yeri de kullanılamaz hâle getiriyorsa ikisini de dolu işaretledik.

Örneğin [DSC_9405.JPG](raw/DSC_9405.JPG) için [labels.csv](labels.csv) dosyasındaki `010001` kaydı P2 ve P6’nın dolu olduğunu gösteriyor. [Etiket kontrol tablosunda](etiket_kontrol.csv) aynı fotoğrafın kontrol ve onay kayıtları bulunuyor.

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

## Özgün çekim arşivi

[Google Drive — DSC_9341.JPG–DSC_9441.JPG (101 özgün fotoğraf)](https://drive.google.com/drive/folders/14FXvo-1EYdwsLn4JRYFYa27Zj57EDG7t?usp=sharing). Bağlantı ekip tarafından verilen proje bağlantıları belgesinden alınmıştır. Teslimden önce öğretim elemanının erişimini kontrol edin.
