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
