# ParkVision veri seti

Fiziksel otopark maketinde çekilen 101 kaynak JPG: DSC_9341.JPG–DSC_9441.JPG. Altı park alanı (P1–P6) için boş/dolu etiketleri kullanılır.

- Kaynak fotoğraflar: yaklaşık 420 MB; orijinal arşiv ekip tarafından Google Drive'da saklanır.
- Çalışma kopyaları: V1.1 teslim paketindeki data/raw/ (uzun kenar en fazla 1500 piksel).
- data/labels.csv: P1–P6, düzen ve geliştirme/test ayrımı.
- data/manifest.csv: kaynak ve çalışma kopyalarının dosya eşlemesi ve hash kayıtları.
- Aynı doluluk düzenine ait görüntüler geliştirme ve test arasında bölünmez. Mevcut ayrım 72 geliştirme / 29 test.
- Bu dalda fotoğraflar ve CSV dosyaları henüz yüklenmemiştir.

## İnceleme görevi

Samet: görüntü hizalama, perspektif düzeltme, ROI ve etiket kontrolü. Talha: karşılıklı etiket incelemesi ve doluluk analizi. Öğrencilerin kendi testleri ve gerçek değişiklikleri PR ile belgelenecektir. Her düzenin üç farklı koşulu ve bağımsız çekim oturumu ayrıca doğrulanmalıdır.

Bu belge mevcut V1.1 paketinden hareketle ChatGPT tarafından hazırlanıp yüklenmiştir; tek başına öğrenci tarafından gerçekleştirilmiş bireysel yazılım katkısı olarak beyan edilmez. Orijinal fotoğrafların erişim bağlantısı, ekip paylaşım izinlerini ve kişisel içerik/EXIF bilgilerini kontrol ettikten sonra eklenmelidir.
