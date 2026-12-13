# ParkVision — Dijital Görüntü İşleme dönem projesi

**KTO Karatay Üniversitesi · Proje 08 · 2026–2027 Güz**  
Samet Aydemir (221450081), Talha Bektaş (221450052)

Bu Markdown raporu, teslim edilen 23 sayfalık PDF ve ana dalın de81ee56ee218ca0ee7ae172e6ae29a5145370ee sürümündeki kayıtlar esas alınarak hazırlanmıştır. Yeni deney yapılmış gibi sunulmaz.

## 1. Problem ve hedef
Altı park yerinden hangilerinin kullanılabilir olduğunu fiziksel maket fotoğrafından belirlemek. Bir araç iki park yerini kullanılamaz hâle getiriyorsa her ikisi de dolu etiketlenir. Sonuçlar kontrollü makete aittir.

## 2. Veri ve deney düzeni
101 özgün çekim, 35 doluluk düzeni, 606 alan etiketi. Geliştirme: 72 fotoğraf, 22 düzen; test: 29 fotoğraf, 13 farklı düzen. Aynı düzen iki kümeye dağılmamıştır. Boş referans DSC_9346 geliştirme kümesindedir. İlk 100 çalışma dosyası küçültülmüş kopyadır; son fotoğraf özgün boyuttadır. [Veri açıklaması](data/README.md), [etiketler](data/labels.csv), [kontrol kayıtları](data/etiket_kontrol.csv), [manifest](data/manifest.csv).

## 3. Yöntem
Dört köşe ile 840×594 piksele homografi; Lab renk uzayı, Gauss filtresi ve koridor medyanıyla aydınlatma dengeleme; P1–P6 için 188×130 piksel ölçüm alanı. 5×5 eliptik morfolojik açma/kapama. Arka plan farkı: mutlak fark >35, doluluk eşiği %6. Kenar: Canny 45/115, referans kenarı 9×9 genişletme, doluluk eşiği %2. Birleşik: renk farkı >19, parlak fark >58 ve 15×15 kenar komşuluğu ile fark maskesinin birleşimi, doluluk eşiği %12,5. Yöntemlerin seçimi geliştirme makro F1 değerine dayanır; eşik taramasının ayrıntılı geçmişi ayrıca belgelenmelidir. [Kod](src/vision.py), [eşikler](data/config.json). Öğrenilen sınıflandırıcı veya yapay zekâ çıkarımı yoktur.

## 4. Karşılaştırmalı sonuçlar
| Küme | Yöntem | Doğru alan | Doğruluk | Makro F1 | Boş yer sayısı MAE |
|---|---|---:|---:|---:|---:|
| Geliştirme | Fark | 420/432 | %97,22 | 0,9736 | 0,1667 |
| Geliştirme | Kenar | 426/432 | %98,61 | 0,9856 | 0,0833 |
| Geliştirme | Birleşik | 431/432 | %99,77 | 0,9974 | 0,0139 |
| Test | Fark | 174/174 | %100 | 1,0000 | 0 |
| Test | Kenar | 174/174 | %100 | 1,0000 | 0 |
| Test | Birleşik | 173/174 | %99,43 | 0,9912 | 0,0345 |

303 kayıtlı tahmin dizisi 13 Aralık 2026 tarihinde ChatGPT tarafından etiketlerle yeniden karşılaştırılmış, yukarıdaki ölçümler doğrulanmıştır. Bu işlem görüntü işleme kodunun yeniden yürütülmesi değildir. [Tahminler](results/talha/predictions.csv), [ölçümler](results/talha/metrics.csv).

## 5. İleri hedef ve hata analizi
DSC_9401 P5 yanlış dolu, DSC_9435 P2 yanlış boş (birleşik yöntem). Tek bir eşik değişimi iki hatayı aynı anda çözmez. Testte altı çizgi ihlali karesinin 35/36 alanı birleşik yöntemle doğru; örtülme yalnızca bir fotoğrafla temsil ediliyor. A3/A4 koordinat incelemesinde 429/606 alan ölçülebilmiş; baskı geçişi kesin bilinmiyor. [Hata örnekleri](results/samet/README.md), [koordinat incelemesi](results/samet/koordinatlar/README.md).

## 6. Uygulama ve tekrar üretim
Windows'ta Python 3.12 ve ParkVision.bat; komut satırında:
```sh
python -m pip install -r requirements.txt
python -m tools.verify
python main.py --evaluate
python -m unittest discover -s tests
```
Önceki teknik kayıtta 20 test başarılı olarak bildirilmiştir. Bu incelemede güncel uygulama yeniden çalıştırılmadığından yeni test sonucu iddia edilmez. [Kullanım kılavuzu](docs/kullanim_kilavuzu.md).

## 7. Ekip katkıları ve açık konular
README'deki görev dağılımına göre Samet veri/ön işleme, Talha kenar/morfoloji/arayüz/ölçüm görev alanına sahiptir. Fotoğraf çekimi ve kontrol ortak çalışma olarak bildirilmiştir. PR #2 ve #3 Samet hesabından açılmış ve birleştirilmiştir; bireysel Talha kod katkısı ve ekip üyesi incelemesi bu kayıtlarda doğrulanmamıştır. Yapay zekâ desteği [YapayZeka.md](YapayZeka.md) içinde açıklanır. Öğrenciler gerçek katkılarını ve kaynak okumalarını ayrıca doğrulamalıdır.

## 8. Sonuç ve sınırlılıklar
Klasik yöntemlerle maket üzerinde güçlü sonuçlar elde edilmiştir. Gölge/ışık/açı koşullarının düzen bazında kayıtları, ayrı test çekim oturumu ve tamamen boş test sahnesi eksiktir. 35 düzenin yalnızca 13'ünde en az üç fotoğraf vardır; çekim koşulları henüz doğrulanmamıştır. Yeni test verisi mevcut sabit eşiklerle değerlendirilmeli, eşikler yeni test sonuçlarına göre ayarlanmamalıdır. Sentetik ön geliştirme ve web araştırması ana sonuçlara dahil değildir.

## 9. Kaynaklar
[Literatür incelemesi](Literatur.md). Öğrenci doğrulaması tamamlanmadan tüm kaynakların ekipçe okunduğu iddia edilmez.
