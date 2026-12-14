# ParkVision — Dijital Görüntü İşleme dönem projesi

**KTO Karatay Üniversitesi · Proje 08 · 2026–2027 Güz**  
Samet Aydemir (221450081), Talha Bektaş (221450052)

[Tam proje raporu (PDF)](docs/ParkVision_Final_Raporu.pdf) · Deney sürümü: `de81ee5`.

## 1. Problem ve hedef
Altı park yerinden hangilerinin kullanılabilir olduğunu fiziksel maket fotoğrafından belirlemek. Bir araç iki park yerini kullanılamaz hâle getiriyorsa her ikisi de dolu etiketlenir. Sonuçlar kontrollü makete aittir.

## 2. Veri ve deney düzeni
101 özgün çekim, 35 doluluk düzeni, 606 alan etiketi. Geliştirme: 72 fotoğraf, 22 düzen; test: 29 fotoğraf, 13 farklı düzen. Aynı düzen iki kümeye dağılmamıştır. Boş referans DSC_9346 geliştirme kümesindedir. İlk 100 çalışma dosyası küçültülmüş kopyadır; son fotoğraf özgün boyuttadır. [Veri açıklaması](data/README.md), [etiketler](data/labels.csv), [kontrol kayıtları](data/etiket_kontrol.csv), [manifest](data/manifest.csv).

## 3. Yöntem
Dört köşe ile 840×594 piksele homografi; Lab renk uzayı, Gauss filtresi ve koridor medyanıyla aydınlatma dengeleme; P1–P6 için 188×130 piksel ölçüm alanı. 5×5 eliptik morfolojik açma/kapama. Arka plan farkı: mutlak fark >35, doluluk eşiği %6. Kenar: Canny 45/115, referans kenarı 9×9 genişletme, doluluk eşiği %2. Birleşik: renk farkı >19, parlak fark >58 ve 15×15 kenar komşuluğu ile fark maskesinin birleşimi, doluluk eşiği %12,5. Eşik seçiminde geliştirme kümesindeki makro F1, ardından MAE ölçütü esas alınır. [Kod](src/vision.py), [eşikler](data/config.json). Öğrenilen sınıflandırıcı veya yapay zekâ çıkarımı yoktur.

## 4. Karşılaştırmalı sonuçlar
| Küme | Yöntem | Doğru alan | Doğruluk | Makro F1 | Boş yer sayısı MAE |
|---|---|---:|---:|---:|---:|
| Geliştirme | Fark | 420/432 | %97,22 | 0,9736 | 0,1667 |
| Geliştirme | Kenar | 426/432 | %98,61 | 0,9856 | 0,0833 |
| Geliştirme | Birleşik | 431/432 | %99,77 | 0,9974 | 0,0139 |
| Test | Fark | 174/174 | %100 | 1,0000 | 0 |
| Test | Kenar | 174/174 | %100 | 1,0000 | 0 |
| Test | Birleşik | 173/174 | %99,43 | 0,9912 | 0,0345 |

Tablodaki değerler 303 kayıtlı tahmin dizisi ve gerçek etiketlerden yeniden hesaplanmıştır. Bu kontrol, kayıtlı sonuçların tutarlılığını ölçer. [Tahminler](results/talha/predictions.csv), [ölçümler](results/talha/metrics.csv).

## 5. İleri hedef ve hata analizi
DSC_9401 P5 yanlış dolu, DSC_9435 P2 yanlış boş (birleşik yöntem). Tek bir eşik değişimi iki hatayı aynı anda çözmez. Testte altı çizgi ihlali karesinin 35/36 alanı birleşik yöntemle doğru; örtülme yalnızca bir fotoğrafla temsil ediliyor. A3/A4 koordinat incelemesinde 429/606 alan ölçülebilmiş; baskı geçişi kesin bilinmiyor. [Hata örnekleri](results/samet/README.md), [koordinat incelemesi](results/samet/koordinatlar/README.md).

**Gölge ve ışık dayanıklılığı (dijital ek deney).** Kayıtlı eşiklerle beş bozulma denendi: tüm görüntüde %60 karartma ve %130 parlatma, üç farklı yerel gölge. Bütün görüntüdeki ışık değişiminde üç yöntem de orijinale yakın kaldı (test F1 ≥ 0,994). Koridoru kesen çapraz gölgede arka plan farkı ve birleşik yöntem gölgedeki boş alanları dolu saydı (test F1 0,682, 84 yanlış dolu). Kenar yöntemi 0,904'te kaldı. Birleşik yöntemdeki hatanın nedeni, aydınlatmayı tek bir koridor medyanıyla normalize etmek: koridor gölgede kalınca bütün kare aşırı parlatılıyor. Bozulmalar dijital olduğu için gerçek gölgeli çekimin yerine geçmez. [Dayanıklılık deneyi](results/talha/README.md#gölge-ve-ışık-değişiminde-dayanıklılık-ek-deney), [betik](tools/robustness.py).

## 6. Uygulama ve tekrar üretim
Windows'ta Python 3.12 ve ParkVision.bat; komut satırında:
```sh
python -m pip install -r requirements.txt
python -m tools.verify
python main.py --evaluate
python -m unittest discover -s tests
```
Proje deney kayıtlarında 20 başarılı otomatik test bulunmaktadır. Ekibin son çalışma bildirimine göre uygulama kontrolü ve geliştirme eşik taraması yerel bilgisayarda tamamlanmıştır. Eşik taramasının çıktı dosyası `results/esik_karsilastirmasi.csv` olarak üretilir. [Kullanım kılavuzu](docs/kullanim_kilavuzu.md).

## 7. Ekip çalışması
Samet Aydemir’in görev alanı veri seti, ön işleme, perspektif düzeltme ve arka plan farkıdır. Talha Bektaş’ın görev alanı kenar tespiti, morfolojik işlemler, doluluk analizi, arayüz ve performans ölçümleridir. Gölge ve ışık dayanıklılığı deneyi (`tools/robustness.py`, `tests/test_robustness.py`) Talha’nın performans değerlendirmesi kapsamındaki katkısıdır. Fotoğraf çekimi, etiket kontrolü ve uygulama denemeleri ortak çalışmalardır. GitHub katkı kayıtları [PR #2](https://github.com/aydemirsamet/ParkVision/pull/2), [PR #3](https://github.com/aydemirsamet/ParkVision/pull/3) ve [README](README.md) üzerinden incelenebilir. Ekip katkılarının kayıt durumu [teslim kayıtlarında](docs/final_teslim_kontrol.md), kullanılan yapay zekâ desteği [YapayZeka.md](YapayZeka.md) dosyasında açıklanır.

## 8. Sonuç ve sınırlılıklar
Klasik yöntemlerle maket üzerinde güçlü sonuçlar elde edilmiştir. Deney 35 doluluk düzenini kapsar; bunların 13'ünde en az üç kare bulunmaktadır. Işık ve açı koşullarının tüm düzenler için ayrıntılı kaydı ve bağımsız çekim oturumu bilgisi bulunmadığından sonuçlar mevcut maketle sınırlı yorumlanmalıdır. Tamamen boş maket örnekleri geliştirme kümesindedir. Yeni test verisi mevcut sabit eşiklerle değerlendirilmeli, eşikler yeni test sonuçlarına göre ayarlanmamalıdır. Sentetik ön geliştirme ve web araştırması ana sonuçlara dahil değildir.

## 9. Kaynaklar
[Literatür incelemesi](Literatur.md) · [Tam rapor ve kaynakça](docs/ParkVision_Final_Raporu.pdf).
