# ParkVision kullanım kılavuzu

ParkVision, maketteki altı park alanını bir fotoğraf üzerinden inceler. Örnek fotoğraflar ve boş otopark referansı proje klasöründe hazırdır.

![ParkVision ana ekranında P2 ve P6 dolu](arayuz.png)

## Kurulum

Python 3.12 kullanın. ZIP indirdiyseniz önce dosyaları çıkarın. Terminali `main.py` dosyasının bulunduğu klasörde açın. Aşağıdaki kurulum komutlarını ilk çalıştırmada bir kez kullanmanız yeterli.

### Windows

Python 3.12 ve Python başlatıcısı kuruluysa ZIP’i çıkardıktan sonra `ParkVision.bat` dosyasına çift tıklayabilirsiniz. Bu dosya proje içinde sanal ortam oluşturur, gerekli paketleri kontrol eder ve uygulamayı açar. İlk kurulum internet bağlantısı gerektirir. Komutları kendiniz çalıştırmak isterseniz PowerShell’i kullanabilirsiniz.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

### Linux ve macOS

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

Sonraki açılışlarda yalnızca son komutu çalıştırın. Kılavuzun devamında `python` yazan yerlerde sanal ortamın Python yolunu da kullanabilirsiniz.

## Fotoğrafı inceleme

1. Açılışta **DSC_9405.JPG** görünür. P2 ve P6 doludur. Yeşil kutular boş, kırmızı kutular dolu alanları gösterir.
2. Alt listeden başka bir kare seçin veya **Fotoğraf aç** ile JPG ya da PNG yükleyin. Kendi çekiminizde maketin dört köşesi ile PARKVISION yazısı görünsün.
3. **Orijinal** çekimi, **Hizalanmış** üstten görünümü, **Maske** yöntemin işaretlediği pikselleri, **Sonuç** ise park kutularını gösterir.
4. **Yöntem** listesinden arka plan farkını, kenar yöntemini veya birleşik yöntemi seçin. Yan paneldeki yüzde, park alanının incelenen kısmında işaretli piksellerin oranıdır. Örneğin birleşik yöntemde %12,5 ve üzeri dolu sayılır. Karar, ekranda yuvarlanmadan önceki oran üzerinden verilir.
5. Eşiği değiştirince sonuç anında güncellenir. **Sıfırla** seçili yöntemin kayıtlı eşiğini geri getirir. Yöntem değiştirildiğinde yeni yöntemin eşiği yüklenir. Bu ayarlar deney dosyasını değiştirmez.
6. **Sonucu kaydet** seçili görünümden bağımsız olarak kutuları ve doluluk sayısını içeren PNG dosyası oluşturur.

## Üç yöntemin ayrıldığı örnek

**Çizgi ihlali** düğmesi DSC_9435.JPG fotoğrafını açar. Birleşik yöntemde P2 boş görünüyor. **Maske** görünümüne geçip yöntemi **Kenar** olarak değiştirin. P2 bu kez dolu sayılıyor. Sağ paneldeki **Farklı karar** uyarısı, seçili eşikle elde edilen sonucu diğer iki yöntemin kayıtlı eşiklerdeki kararlarıyla karşılaştırır. Uyarı çıkan alanı fotoğraf üzerinde kontrol edin. Etiketle karşılaştırmak için [deney sonuçlarına](../results/talha/README.md) bakabilirsiniz.

## Komut satırı

```sh
python main.py --image data/raw/DSC_9405.JPG --method hybrid --output results/ornek.png
python main.py --evaluate
python -m unittest discover -s tests
```

İlk komut tek fotoğrafı işler. Yöntem seçenekleri `difference`, `edge` ve `hybrid`. İkinci komut 101 fotoğrafı işler ve `results/talha/` içindeki ölçüm tablolarını, grafikleri ve altı örneği yeniden üretir. Grafikler için DejaVu Sans veya Arial gerekir. Üçüncü komut testleri çalıştırır.

## Sınırlar

- Uygulama bu maketin yerleşimine göre ayarlanmıştır. Başka bir otoparkta kutuların ve boş referansın yeniden belirlenmesi gerekir.
- Manifestteki dosya özetiyle eşleşen fotoğraflar kayıtlı yönü ve varsa köşe bilgilerini kullanır. Diğer fotoğraflarda yön ve köşeler otomatik bulunur. Çok düşük kontrastta uygulama yeni fotoğraf ister. Çizgiler kutulardan uzaksa fotoğrafı daha yukarıdan ve düzgün ışıkta tekrar çekin.
- Canlı kamera bağlantısı yoktur. Arayüzün otomatik kontrolü Linux üzerinde sanal ekran modunda yapılmıştır.
