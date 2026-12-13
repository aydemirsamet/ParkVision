# Projede yapay zekâ kullanımı

13 Aralık 2026 · ChatGPT (GPT-6.2) ve Codex

Maket fotoğraflarını ekip olarak çektik. Verileri düzenlerken, etiketleri kontrol ederken ve OpenCV kodlarını hazırlarken ChatGPT’den yardım aldık. Arayüz, deneyler, kaynak taraması ve proje metinlerinde de bu araçtan yararlandık. Kaynak taraması erişilebilen bibliyografik kayıtlar, özetler ve metin parçalarıyla sınırlıydı.

Park yerlerinin doluluğunu Python ve OpenCV ile hesaplıyoruz. Program çalışırken bir yapay zekâ modeli kullanmıyor.

## Deneyler ve dosyalar

V1.1 için önceki kayıtta altı otomatik test ve bir komut satırı örneği yer alıyor. Ayrıca 101 fotoğraftaki 606 etiket araç desteğiyle gözden geçirildi.

Codex, [doğrulama betiğini](tools/verify.py) yazıp Samet’in dalında çalıştırdı. [Sonuçları ve örnek görüntüleri](results/samet/README.md) depoya ekledi ve Markdown dosyalarını düzenledi. Bu ilk otomatik kontrol Windows arayüzünü ve canlı kamerayı kapsamıyordu.

## GitHub kayıtları

ChatGPT desteğiyle depoya aktarılan ilk dosyalar

- Görüntü işleme: `082615b022cf8a7e28b7728c6ebc88c067e38607`
- Veri etiketleri: `2b0a83bfb36a2d3afe64d9aa93523a3e626cc9ec`

Codex’in yaptığı kontroller otomatik. Bireysel katkılar ve ekip içi incelemeler için GitHub’daki commit ve PR kayıtları esas alınır.

## Görüntü yönü

Codex, otomatik yön seçimi için Sobel tabanlı değişikliği ve [yön testlerini](tests/test_orientation.py) hazırladı. DSC_9343 fotoğrafındaki başlığın konumunu kontrol ederek iki dosyadaki yön kaydını düzeltti ve deneyi tekrar çalıştırdı.

## Park alanlarının koordinat kontrolü

Ekip her iki baskıyı kullandığını ve ilk 60–70 karenin A3 olduğunu belirtti. Codex bu bilgiye göre [koordinat kontrolünü](results/samet/koordinatlar/README.md), ölçüm betiğini ve testleri hazırladı. Son 31 karenin A4 olduğu varsayımı raporda ayrıca belirtildi.

## Masaüstü uygulaması ve değerlendirme

Codex, `talha-occupancy-ui` dalında önceki görüntü işleme kodunu modüllere ayırdı. PySide6 arayüzünü, komut satırı girişini, değerlendirme kodunu, testleri ve kullanım kılavuzunu hazırladı. Deney tabloları ve grafikler aynı fotoğraflar ve kayıtlı eşiklerle üretildi. Önceki karar tablosuyla 303 tahmin karşılaştırıldı. Dalın adı görev alanını gösteriyor. Ekip, kodları birlikte incelediğini ve uygulamayı çalıştırdığını bildirdi. Bu çalışma [README’de](README.md) ortak katkı olarak yer alıyor. GitHub’daki PR inceleme kayıtları ayrı tutuluyor.

Codex, [teknik inceleme notunu](docs/samet_inceleme.md) hazırladı. Köşe ve kontrast kontrolünü, kopyalanan fotoğraflar için içerik eşleştirmesini, yöntemler arasındaki karar farkı uyarısını, ek testleri ve Windows başlatıcısını Talha dalına ekledi. Samet ve Talha daha sonra kendi bilgisayarlarında `ParkVision.bat` dosyasını çalıştırıp 101 fotoğrafı birlikte kontrol ettiklerini ve sonuçlarda hata fark etmediklerini bildirdi.


---

## Oturum — 13 Aralık 2026 / Final teslim denetimi

### Oturum bilgileri
- Katılan öğrenci: öğrenci tarafından doğrulanacak.
- Araç: ChatGPT (GPT-6.2).
- Amaç: yönerge, PDF rapor ve GitHub ana dalı arasındaki uyumu incelemek; eksik teslim dosyalarını hazırlamak.
- İlgili uygulama: final-teslim-kontrol dalı; [PR #4](https://github.com/aydemirsamet/ParkVision/pull/4).

### Yapay zekâ katkısı
| İş | Katkı türü | Dosya | Uygulama durumu |
|---|---|---|---|
| 303 kayıtlı tahminin metriklerini yeniden hesaplama | Sonuç yorumlama | results/talha/predictions.csv, data/labels.csv | Tablo üzerinden doğrulandı; görüntü algoritması yeniden çalıştırılmadı |
| Literatür incelemesi | Literatür desteği | Literatur.md | Taslak dosyaya eklendi |
| Markdown proje raporu | Dokümantasyon | Rapor.md | Dosyaya eklendi |
| Teslim ve yeni çekim planı | Dokümantasyon | docs/final_teslim_kontrol.md | Dosyaya eklendi |
| Geliştirme eşik taraması | Kod üretimi | tools/compare_thresholds.py | Dosyaya eklendi; gerçek fotoğraflarla yürütülmedi |

### Yöntem ve ders kapsamına uygunluk
Mevcut fark, Canny ve birleşik maskelerin karar eşiklerini yalnız geliştirme verisinde karşılaştıran betik önerildi. Test sonuçlarına göre eşik değiştirilmedi. Yeni model ya da öğrenilen sınıflandırıcı eklenmedi.

### Literatür taramasına yapay zekâ katkısı
| Kaynak veya arama | Yapılan işlem | Erişim ve doğrulama | Literatur.md katkısı |
|---|---|---|---|
| Canny (1986), Liu vd. (2013), Pratomo vd. (2021) | Kenar/fark tabanlı yöntemleri araştırma | Yayın/künye ve özet okundu | Taslak satırlar eklendi |
| PKLot (2015) | Veri ve genelleme sınırlılığı | Makale arama özeti ve yazar veri seti sayfası incelendi; yayıncı tam metni açılamadı | Eklendi; öğrenilen sınıflandırıcı kullanılmıyor |
| Gálvez del Postigo vd. (2015) | Arka plan farkı ve çizgi ihlali | Yayın sayfasında yöntem ve sonuç bölümleri incelendi | Eklendi |
| OpenCV morfoloji | Teknik referans | Dokümantasyon arama sonucu incelendi | Eklendi |

### Doğrulama ve açık sorunlar
101 etiket ve 303 tahmin dizisi karşılaştırıldı; rapordaki F1 ve MAE değerleri tutarlı. 35 düzen arasında geliştirme/test çakışması yok. 13 düzenin en az üç karesi var, ancak fiziksel çekim koşulları doğrulanmadı. Güncel uygulama ve yeni eşik betiği gerçek fotoğraflarla yeniden yürütülmedi. Ayrı çekim, öğrenci incelemeleri ve bireysel kod katkısı bekliyor.

### Öğrencinin dolduracağı bölüm
- Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?
- Hangi kodu ve sonucu kendimiz kontrol ettik?
- Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?
- Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?
- Bu oturumda ne öğrendik?
- Kaydı kontrol eden öğrenciler:


## Ek doğrulama — 13 Aralık 2026

Bu ek, kaynak erişim durumlarının web üzerinden doğrulanmasını, README.md teslim bağlantılarının eklenmesini ve data/cekim_kaydi_sablon.csv boş kayıt şablonunu kapsar. Canny, Liu vd. ve Pratomo vd. özetleri; Gálvez del Postigo vd. yayın sayfasının yöntem/sonuç bölümleri; PKLot yazar veri sayfası ve makale arama özeti; OpenCV morfoloji dokümantasyonu incelendi. PKLot yayıncı tam metni açılamadı. GitHub deposunun yerel klonlanması DNS erişim hatası nedeniyle başarısız oldu; güncel görüntü işleme kodu ve eşik betiği yeniden çalıştırılmadı. Öğrenci okuma, gerçek çekim ve PR incelemeleri öğrenci tarafından yapılmalıdır. Mevcut kod, etiket ve deney ölçümleri değiştirilmedi.


## Ek oturum — 13 Aralık 2026 / teslim hazırlığı
- Yapay zekâ katkısı: özgün Drive arşivi bağlantısı ve teslim durumuna ilişkin notlar dosyaya eklendi. Kaynak künyeleri Canny, Liu vd., Pratomo vd., PKLot ve Gálvez del Postigo vd. için web yayın/özet kayıtlarıyla tekrar karşılaştırıldı; PKLot yayın sayfasının özeti ve giriş bölümü erişilebilir. Öğrencilerin kaynakları bizzat okuduğu doğrulanmadı.
- Öğrenci bildirimi: uygulama kendi bilgisayarlarında son kez çalıştırıldı; mevcut 101 çekimle devam edilecek. Bu bildirim yapay zekânın yürüttüğü test değildir. Yerel GitHub klonlama bu oturumda DNS nedeniyle başarısız; eşik deneyinin gerçek fotoğraflarla yürütülmesi doğrulanmadı.
- Öğrencinin dolduracağı değerlendirme: hangi kod ve kaynaklar kontrol edildi, hangi değişiklikler yapıldı, ne öğrenildi, kontrol eden öğrenciler:


## Oturum — 13 Aralık 2026 / Belge düzenlemesi

- Araç: ChatGPT (GPT-6.2).
- Katkı: Literatur.md, Rapor.md, README.md ve docs/final_teslim_kontrol.md dosyalarındaki tekrarlanan açıklamalar sadeleştirildi, PDF rapor bağlantıları eklendi.
- Uygulama durumu: Dosya güncellemeleri GitHub üzerinden gerçekleştirildi. Kaynak kodu, fotoğraflar, etiketler ve deney sonuçları değiştirilmedi.
- Doğrulama: Ekip, yerel eşik karşılaştırmasını tamamladığını bildirdi. CSV çıktısı henüz depoda bulunmadığından sayısal sonuçlar bu oturumda doğrulanmadı. Öğrenci kaynak incelemeleri ve bireysel PR kayıtları doğrulanmış sayılmadı.
- Öğrenci değerlendirmesi: Önceki oturumdaki öğrenci bölümünde gerçek çalışma ve kontroller belirtilmelidir.

## Açıklama — 13 Aralık 2026

Uygulamanın veya eşik betiğinin yapay zekâ tarafından yeniden çalıştırılmadığına ilişkin önceki kayıtlar, ekibin kendi bilgisayarında yaptığı çalışmaları kapsamaz. Ekip uygulama kontrolünü ve eşik karşılaştırmasını tamamladığını bildirmiştir. Bu oturumda ChatGPT teknik belgelerin anlatımını ve bağlantılarını düzenledi; deney verileri ve kaynak kodu değişmedi. [Deney ve teslim kayıtları](docs/final_teslim_kontrol.md).
