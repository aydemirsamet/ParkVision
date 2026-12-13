# Yapay zekâ kullanım kaydı

Bu dosyada yalnızca bu çalışma oturumu doğrulanmıştır; eski sohbet kayıtları birleştirilmemiştir.

## Oturum — 13.12.2026

### Oturum bilgileri
- Katılan öğrenci veya öğrenciler: öğrenci tarafından doğrulanacak (proje ekibi Samet AYDEMİR ve Talha BEKTAŞ).
- Kullanılan araç: ChatGPT, GPT-6.2.
- Amaç: ParkVision gerçek maket veri setini işleyen klasik OpenCV proje paketini oluşturmak.
- İlgili uygulama commit'i veya PR: öğrenci sonradan ekleyecek.

### Yapay zekâ katkısı

| İş | Katkı türü | Dosya / fonksiyon | Uygulama durumu |
|---|---|---|---|
| 101 kaynak JPG arşivini açma, listeleme, görsel ön etiketleme | Veri hazırlığı | data/labels.csv, manifest.csv | Uygulandı; ekip ikinci kontrolü yok |
| Homografi, ROI, Lab, fark, Canny, morfoloji | Kod üretimi | src/vision.py | Uygulandı, ölçüldü |
| Eşik adayları, F1 ve MAE | Test hazırlama / sonuç | src/evaluate.py | 72 dev / 29 test çalıştırıldı |
| Arayüz ve CLI, isteğe bağlı video | Kod üretimi | src/app.py | CLI kontrolü; GUI/kamera cihazda doğrulanmadı |
| Çalıştırma ve sonuç dokümantasyonu | Dokümantasyon | README.md, Rapor.md | Dosyaya eklendi |
| Kaynak araştırma ve yöntem karşılaştırma | Literatür | Literatur.md | Bibliyografi/özet parçaları; tam metin doğrulaması eksik |

### Yöntem ve ders kapsamına uygunluk
Klasik Lab renk uzayı dönüşümü, Gaussian filtre, kontur, perspektif dönüşümü, Canny,
mutlak fark, eşikleme ve morfoloji uygulanmıştır. Çalışan program hiçbir AI modeline,
görüntü yorumlama API'sine, OCR ya da öğrenilmiş sınıflandırıcıya başvurmaz.
Fotoğraf etiketleme yapay zekâ desteğiyle yapıldı; algoritmanın tahminlerine etiketler
verilmez. Geliştirme ve testin ayrımı etiket düzenleri bazında yapılmıştır.

### Literatür taramasına yapay zekâ katkısı

| Kaynak veya konu | İşlem | Erişim/doğrulama | Katkı |
|---|---|---|---|
| Gálvez del Postigo vd., 2015 | Bibliyografi ve yöntem | Yayıncı/TRID özet parçaları; tam metin yok | Dosyaya eklendi |
| Tătulea vd., 2019 | Bibliyografi ve yöntem | Özet/metin parçaları; tam metin yok | Dosyaya eklendi |
| Li vd., 2023 | Yöntem ve koşul sonucu | Özet/metin parçaları; tablo tam doğrulanmadı | Dosyaya eklendi |
| Canny 1986 | Kuramsal kaynak | DOI, bibliyografik kayıt ve özet | Dosyaya eklendi |
| OpenCV Canny ve morfoloji | Teknik belge | İndekslenmiş doküman metinleri | Dosyaya eklendi |

### Doğrulama ve açık sorunlar
- Gerçek RAR arşivinden 101 JPG çıkarıldı; kaynak ve çalışma kopyalarının hash'leri alındı.
- Çalışma kopyalarında 72 geliştirme ve 29 ayrılmış test resmi üzerinde üç yöntem yürütüldü.
- Test birleşik yöntemi: 173/174, F1=0,9912; MAE=0,0345. Test sonrası eşik değiştirilmedi.
- DSC_9435 çizgi aşma hatası belgelendi.
- Etiketlerin öğrenciler tarafından çift kontrolü, çekim tarih/oturum doğrulaması, 20 düzen × 3 koşul,
  ayrı yeni oturum, Windows GUI ve gerçek video, kaynak tam metinleri henüz doğrulanmadı.
- GitHub bireysel katkı/PR/commit kimliği üretilmedi ve öğrenci adına beyan edilmedi.

### Öğrencinin dolduracağı bölüm
- Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?
- Hangi kodu ve sonucu kendimiz kontrol ettik?
- Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?
- Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?
- Bu oturumda ne öğrendik?
- Kaydı kontrol eden öğrenciler:

Teknik doğrulama: 6 otomatik birim/entegrasyon testi geçti, CLI örneği P1–P4 dolu / P5–P6 boş sonucunu verdi. Windows GUI ve kamera denenmedi.


## 13.12.2026 — İkinci görsel kontrol
101 orijinal JPG ve P1–P6 etiketleri (606 karar) ChatGPT tarafından yeniden görsel karşılaştırıldı. Belirgin uyuşmazlık görülmedi; etiketler, bölünme, eşikler ve mevcut ölçümler değiştirilmedi. Çizgi aşımı (21 kare) ve el örtülmesi (1 kare) için mevcut kullanılabilirlik kuralı korundu. `data/etiket_kontrol.csv` inceleme kaydıdır; Samet ve Talha onay sütunları öğrencilerce doldurulacaktır. Bu inceleme bağımsız öğrenci kontrolü yerine geçmez. Yeni çekim oturumu ve 20 düzen × 3 koşul henüz belgelenmemiştir. GitHub işlemleri yapılmamıştır.

## GitHub hazırlığı — 13.12.2026

- Araç: ChatGPT (GPT-6.2).
- Veri seti açıklaması ve görev planı, Samet'in hesabındaki çalışma dalına yapay zekâ desteğiyle eklendi. Veri açıklaması teknik içerikle sınırlandırıldı; yardımın kaydı bu dosyada tutulur.
- İlgili commit: 990643ccafd9076844bc3462cfdb527b1296a15a.
- Bu işlem tek başına bireysel görüntü işleme geliştirmesi veya öğrenci incelemesi değildir. Öğrenci katkıları ve karşılıklı incelemeler henüz doğrulanmadı.
- Öğrencinin kendi değerlendirmesi ve sonraki commit/PR: öğrenci tarafından doldurulacak.


## V1.1 GitHub aktarımı — 13.12.2026

Mevcut ortak başlangıç paketinin vision.py, resize.py, kalibrasyon, yön, eşik ve etiket dosyaları ChatGPT yardımıyla samet-image-processing dalına aktarıldı. Kaynak kod aktarımı yeni bireysel geliştirme olarak değerlendirilmemelidir. İlgili commit'ler: 082615b022cf8a7e28b7728c6ebc88c067e38607 (vision.py), 2b0a83bfb36a2d3afe64d9aa93523a3e626cc9ec (etiketler). Öğrencinin kod ve veri doğrulaması, kendi değişiklikleri ve PR incelemesi beklenmektedir.
