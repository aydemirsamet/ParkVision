# Yapay zekâ kullanım kaydı

**Tarih:** 13.12.2026  
**Araç:** ChatGPT (GPT-6.2)  
**Proje:** ParkVision

## Proje paketi hazırlığı

| Alan | Destek kapsamı |
|---|---|
| Veri hazırlama | 101 fotoğrafın listelenmesi, görsel etiketleme, dosya doğrulama kayıtları |
| Görüntü işleme | Homografi, ROI, Lab dönüşümü, arka plan farkı, Canny ve morfoloji için kaynak kod üretimi |
| Deneyler | Eşik seçimi, geliştirme/test ayrımı, metrik hesaplama ve otomatik testlerin hazırlanması |
| Uygulama | Masaüstü arayüzü, CLI ve video bileşeni için kod üretimi |
| Dokümantasyon | Kurulum, rapor, veri açıklaması ve kaynak araştırması |

Uygulamanın doluluk tespit algoritması klasik OpenCV işlemlerinden oluşur. Çalışma sırasında yapay zekâ modeli, OCR veya eğitilmiş sınıflandırıcı kullanılmaz.

## Teknik doğrulama

V1.1 paketinin kayıtlı deneylerinde 72 geliştirme ve 29 test fotoğrafı kullanıldı. Birleşik yöntemin test sonucu 173/174 doğru park alanı kararı, F1=0,9912 ve boş alan sayısı MAE=0,0345 olarak kaydedildi. Test sonrasında eşikler değiştirilmedi. Altı otomatik test ve CLI örneği çalıştırıldı. Windows arayüzü ve canlı kamera bu test kapsamına dahil değildir.

Literatür desteği Gálvez del Postigo vd. (2015), Tătulea vd. (2019), Li vd. (2023), Canny (1986) ve OpenCV belgelerinin bibliyografik kayıtları, erişilebilen özetleri ve metin parçalarına dayanır; akademik kaynakların tamamı için tam metin incelemesi yapılmış sayılmaz.

## İkinci görsel kontrol

101 fotoğraf ve 606 etiket yapay zekâ desteğiyle yeniden karşılaştırıldı. Belirgin uyuşmazlık görülmedi. 21 çizgi aşımı ve bir el örtülmesi örneğinde mevcut etiketleme kuralı korundu. Bu görsel karşılaştırmayı takiben proje dosyalarının öğrenci tarafından da kontrol edildiği bildirilmiştir.

## GitHub aktarımı

Ortak V1.1 başlangıç kodları, veri etiketleri ve dokümantasyon ChatGPT yardımıyla çalışma dalına aktarıldı.

- Görüntü işleme: 082615b022cf8a7e28b7728c6ebc88c067e38607
- Veri etiketleri: 2b0a83bfb36a2d3afe64d9aa93523a3e626cc9ec

## Öğrenci değerlendirmesi

13.12.2026 — Öğrenci, proje dosyalarının tamamını kontrol ettiğini bildirmiştir. Bu genel kontrol kaydı, öğrencinin ayrıca gerçekleştirdiği belirli deneylerin veya kod değişikliklerinin kaydı yerine geçmez. Bireysel geliştirme ve karşılıklı kod inceleme kayıtları ilgili GitHub commit ve pull request'leri üzerinden izlenir.
