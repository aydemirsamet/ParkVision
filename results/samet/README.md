# Üç yöntemin karşılaştırması

Geliştirme kümesinde en az hatayı birleşik yöntem yaptı. Test kümesinde ise arka plan farkı ve kenar yöntemi bütün alanları doğru buldu. Aradaki fark tek bir park yerinden kaynaklanıyor.

| Yöntem | Eşik | Geliştirme doğrusu | Test doğrusu | Test makro F1 | Test MAE |
|---|---:|---:|---:|---:|---:|
| Arka plan farkı | 0,06 | 420/432 | 174/174 | 1,0000 | 0,0000 |
| Kenar | 0,02 | 426/432 | 174/174 | 1,0000 | 0,0000 |
| Birleşik | 0,125 | 431/432 | 173/174 | 0,9912 | 0,0345 |

Makro F1, P1–P6 için ayrı hesaplanan dolu sınıfı F1 değerlerinin ortalamasıdır. MAE fotoğraf başına dolu alan sayısındaki mutlak hatanın ortalamasıdır. [303 tahmin kaydı](kararlar.csv) her yöntemin altı kararını P1–P6 sırasıyla gösterir.

## İki test örneği

![Doğru tahmin](dogru/DSC_9405.JPG)

DSC_9405 karesinde P2 ve P6 dolu. Birleşik yöntemin tahmini de etiketteki gibi `010001`. [Gri görüntü](dogru/gray.png) · [Arka plan farkı](dogru/difference.png)

![P2 hatası](hata/DSC_9435.JPG)

DSC_9435 karesinde araç çizgiyi aşıyor. Etikete göre P2 dolu olmalıydı. Birleşik yöntem `110011` yerine `100011` üretti. Bu tek kaçırma 29 karede toplam bir alanlık sayım hatası yarattı. Arka plan farkı bu karede P2’yi doğru belirledi.

[Arka plan farkı](hata/difference.png) · [Yeni kenarlar](hata/edges.png) · [Birleşik maske](hata/hybrid.png)

## Deneyi tekrarlama

Proje kökünde `python -m pip install -r requirements.txt` ve ardından `python -m tools.verify` çalıştırın. Betik iki kare için kayıtlı köşeleri, diğer 99 kare için otomatik köşe tespitini ve tüm karelerde kayıtlı yönü kullanır. Görüntüler 840 × 594 piksele hizalanır. Boş referans DSC_9346.JPG geliştirme kümesindedir. Eşikler config.json dosyasından alındı ve test sonuçlarına göre değiştirilmedi.

S
## Dosya kontrolü

101 JPG dosyasının boyutu ve SHA-256 özeti [manifestteki](../../data/manifest.csv) `package_bytes` ve `package_sha256` alanlarıyla eşleşti. DSC_9441.JPG için kaynak ve paket aynı dosya (4.145.965 bayt). Kalan 100 özgün dosya depoda bulunmadığından kaynak özetleri ayrıca doğrulanamadı. 606 etiket kontrol tablosuyla uyumlu. Aynı doluluk düzeni iki kümeye dağılmıyor.

## Fotoğraf ters gelirse ne oluyor?

İlk yöntemde 101 fotoğrafın 52’sinde otomatik yön ile kayıtlı yön farklıydı. Yeni yöntem, iki kenarda harflerin oluşturduğu parlaklık değişimlerini Sobel filtresiyle ölçüyor. PARKVISION yazısı soldaysa görüntüyü 180 derece döndürüyor. Ölçüm bölgeleri 840 × 594 piksele düzeltilmiş bu makete göre seçildi.

[DSC_9343](../../data/raw/DSC_9343.JPG) fotoğrafında başlık solda olmasına rağmen kayıtta sağ yazıyordu. Yön kaydı düzeltildi. Altı yer de boş olduğu için doluluk etiketi aynı kaldı.

Proje kökünde `python -m unittest discover -s tests` komutuyla yönü ayrıca kontrol edebilirsiniz. Düzeltilmiş yön kayıtlarıyla 101 fotoğrafın tamamı eşleşti. Test ayrıca hizalanmış kareleri ters çevirip başlığın solda bulunduğunu kontrol ediyor. Bu sonuç aynı veri setindeki tutarlılığı gösteriyor. Farklı maketlerde ve canlı kamerada başarı henüz ölçülmedi.

## Park kutuları çizgilere denk geliyor mu?

[A3 ve A4 koordinat kontrolü](koordinatlar/README.md) sabit kutuları baskıdaki çizgilerle karşılaştırıyor. DSC_9347’deki P3 kayması, doğru doluluk kararının tek başına hizalamayı doğrulamaya yetmediğini gösteriyor.
