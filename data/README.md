# ParkVision veri seti

Fiziksel otopark maketinde çekilen 101 kaynak JPG: DSC_9341.JPG–DSC_9441.JPG. Altı park alanı (P1–P6) için boş (0) ve dolu (1) etiketleri kullanılır.

## Dosya yapısı

- Orijinal fotoğraflar: yaklaşık 420 MB.
- `data/raw/`: analizde kullanılan çalışma kopyaları.
- `data/labels.csv`: P1–P6 etiketleri, doluluk düzenleri ve geliştirme/test ayrımı.
- `data/manifest.csv`: kaynak ve çalışma kopyalarının dosya eşlemesi ve hash kayıtları.

## Veri ayrımı

Aynı doluluk düzenine ait fotoğraflar farklı kümelere dağıtılmaz. Mevcut deney planı 72 geliştirme ve 29 test görüntüsünden oluşmaktadır.

## Kontrol ve teslim durumu

Fotoğraflar ve CSV dosyaları henüz bu dala yüklenmemiştir. Orijinal fotoğrafların erişimi, etiketlerin öğrenci kontrolü ve çekim koşulları teslim öncesi doğrulanmalıdır.

Geliştirme ve araç kullanım kayıtları için [YapayZeka.md](../YapayZeka.md) dosyasına bakınız.
