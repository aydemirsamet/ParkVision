# ParkVision

Dijital Görüntü İşleme dersi için altı park yeri olan bir otopark maketi hazırladık. Amacımız, bir fotoğrafa bakarak hangi yerlerin boş olduğunu bulmak. Örneğin bir araç çizgiyi aşıp iki park yerini de kapatıyorsa iki yeri de dolu sayıyoruz.

![P2 ve P6 dolu, diğer dört yer boş](results/samet/dogru/DSC_9405.JPG)

## Fotoğraftan doluluk bilgisine

Fotoğrafları farklı açılardan çektiğimiz için aynı park yeri her karede aynı konuma denk gelmiyor. [Görüntü işleme kodu](src/vision.py) önce maketin dört köşesini kullanarak görüntüyü üstten görünecek şekilde düzeltiyor. Böylece her karede aynı altı bölgeyi karşılaştırabiliyoruz.

Boş otopark fotoğrafını referans aldık. Bir yöntem her bölgedeki parlaklık farkını, diğeri Canny ile bulunan yeni kenarları ölçüyor. Birleşik yöntem renk değişimini de hesaba katıyor. Her yöntem kendi eşiğine göre altı ayrı karar veriyor.

## Masaüstü uygulaması

Windows’ta Python 3.12 kuruluysa proje klasöründeki `ParkVision.bat` dosyasını açın. İlk çalıştırmada bağımlılıklar kurulur.

[Kurulum ve kullanım kılavuzu](docs/kullanim_kilavuzu.md) · [Yöntemlerin karşılaştırması](results/talha/README.md)

`python main.py` ile fotoğraf açabilir, üç yöntemin maskelerini karşılaştırabilir ve işaretli sonucu PNG olarak kaydedebilirsiniz.

![ParkVision masaüstü ekranı](docs/arayuz.png)

## Deneyi çalıştırma

Python 3.12 ile proje klasöründe şu komutları çalıştırabilirsiniz.

```sh
python -m pip install -r requirements.txt
python -m tools.verify
python main.py --evaluate
python -m unittest discover -s tests
```

İlk betik önce [veri setini](data/README.md) kontrol eder. Ardından üç yöntemi 101 fotoğrafta çalıştırır ve [karar tablosunu](results/samet/kararlar.csv) yeniden oluşturur.

29 test fotoğrafında arka plan farkı ve kenar yöntemi 174 alanın tamamını doğru sınıflandırdı. Birleşik yöntem bir alanı kaçırdı. [Deney raporunda](results/samet/README.md) bu fotoğrafı ve işlem adımlarını görebilirsiniz.

[Samet dalının teknik incelemesi ve uygulamadaki düzeltmeler](docs/samet_inceleme.md)

## Birlikte yaptığımız çalışmalar

Samet ve Talha olarak otopark maketinin 101 fotoğrafını profesyonel bir fotoğraf makinesiyle birlikte çektik. Fotoğrafları Google Drive’a yükledik. [Etiket kontrol tablosunda](data/etiket_kontrol.csv) her fotoğraf için ikimizin de onayı yer alıyor.

Projeyi geliştirirken [ChatGPT ve Codex’ten destek aldık](YapayZeka.md). Kodları birlikte inceledik. Windows’ta [ParkVision.bat](ParkVision.bat) dosyasını çalıştırıp 101 fotoğrafın tamamını kendi bilgisayarımızda birlikte denedik. Ekranda gördüğümüz sonuçları kontrol ederken bir hata fark etmedik.

[Otomatik deneyde](results/talha/README.md) her park alanının tahmini kayıtlı etiketle ayrı ayrı karşılaştırıldı. Birleşik yöntemde iki alanın tahmini etiketten farklı çıktı.

## Görev dağılımı

| Ekip üyesi | Sorumluluk alanı |
|---|---|
| Samet Aydemir (@aydemirsamet) | Veri seti hazırlığı, görüntü ön işleme, perspektif düzeltme ve referans görüntü farkı |
| Talha Bektaş (@talha03bektas) | Kenar tespiti ve morfoloji deneyleri, doluluk kararı, masaüstü arayüzü ve performans değerlendirmesi |

[Yapay zekâ kullanım kaydı](YapayZeka.md)
