# Park alanı kararlarının karşılaştırması

29 test fotoğrafının her birinde altı alan var. Arka plan farkı ve kenar yöntemi 174 kararın hepsinde etiketle eşleşti. Birleşik yöntem, DSC_9435 karesinde P2’yi boş saydı. Sonuçlar bu maketin fotoğraflarıyla sınırlı.

## Bilgisayardaki deneme ile otomatik ölçüm

Windows’ta 101 fotoğrafı birlikte gözden geçirirken sonuçlarda hata fark etmedik. Bu denemede kullandığımız yöntem ve eşikler için ayrı bir kayıt yok. [Otomatik ölçüm tablosunda](predictions.csv) ise birleşik yöntem, geliştirme kümesinde DSC_9401’de P5’i dolu, test kümesinde DSC_9435’te P2’yi boş saydı. Etiketlere göre P5 boş, P2 doluydu. Böylece 101 fotoğraftaki 606 alan kararının 604’ü etiketle eşleşti.

## Test sonuçları

| Yöntem | Eşik | Doğruluk | Kesinlik | Duyarlılık | F1 | Makro F1 | MAE |
|---|---:|---:|---:|---:|---:|---:|---:|
| Arka plan farkı | %6 | %100 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,0000 |
| Kenar | %2 | %100 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,0000 |
| Birleşik | %12,5 | %99,43 | 1,0000 | 0,9889 | 0,9944 | 0,9912 | 0,0345 |

![Üç yöntemin test sonuçları](confusion_matrix.png)

Dolu alanı pozitif kabul ettik. Birleşik yöntemde 90 dolu alanın 89’u bulundu. Boş olan 84 alanın hiçbiri dolu sayılmadı. F1 bütün alanlar tek grupta değerlendirilerek hesaplanır. Makro F1, P1–P6 için ayrı ayrı hesaplanan altı F1 değerinin ortalamasıdır. Payda sıfırsa ilgili oran 0 alınır. MAE ise fotoğraf başına dolu alan sayısındaki ortalama mutlak hatadır.

## Birleşik yöntem neden varsayılan?

72 geliştirme fotoğrafında 432 kararın yalnızca biri birleşik yöntemde hatalıydı. Aynı kümede kenar yöntemi 6, arka plan farkı 12 hata verdi. [Kayıtlı yöntem ve eşikler](../../data/config.json) test sonuçlarına bakılarak değiştirilmedi.

![Geliştirme ve test kümelerindeki hata sayıları](method_comparison.png)

## İki örnek

Aşağıdaki diziler P1’den P6’ya sıralıdır. 1 dolu, 0 boş anlamına gelir. Tahminlere tıklayınca üstte işaretli fotoğraf, altta ilgili yöntemin maskesi görünür.

| Fotoğraf | Etiket | Arka plan farkı | Kenar | Birleşik |
|---|---|---|---|---|
| DSC_9405 | 010001 | [010001](examples/DSC_9405_difference.jpg) | [010001](examples/DSC_9405_edge.jpg) | [010001](examples/DSC_9405_hybrid.jpg) |
| DSC_9435 | 110011 | [110011](examples/DSC_9435_difference.jpg) | [110011](examples/DSC_9435_edge.jpg) | [100011](examples/DSC_9435_hybrid.jpg) |

[Ölçüm tablosu](metrics.csv) geliştirme ve test kümelerini ayrı gösterir. [Tahmin tablosunda](predictions.csv) her fotoğraf ve yöntem için ayrı bir kayıt vardır. İkisini de proje kökünden `python main.py --evaluate` komutuyla yeniden oluşturabilirsiniz.

## Gölge ve ışık değişiminde dayanıklılık (ek deney)

Yönergedeki "ışık değişimi" koşulunu ve 08 numaralı konunun ileri hedefindeki gölge kısmını sınamak için `tools/robustness.py` betiğini yazdım. Betik her fotoğrafı kayıtlı köşelerle hizalıyor, sonra hizalanmış görüntüye beş dijital bozulmayı tek tek uyguluyor. Her bozulmada üç yöntem [kayıtlı eşiklerle](../../data/config.json) yeniden karar veriyor. **Eşikler değiştirilmedi.** Deney yalnızca ölçüm yapıyor.

```sh
python -m tools.robustness
```

| Koşul | Uygulanan değişiklik |
|---|---|
| Tüm görüntü %60 karanlık | Bütün piksel değerleri 0,60 ile çarpıldı |
| Tüm görüntü %130 parlak | Bütün piksel değerleri 1,30 ile çarpıldı, 255'te kırpıldı |
| Tek alana düşen gölge | Sol sütunun ortasındaki (P5 çevresi) bölge %55 karartıldı |
| Sağ sütunda gölge | P1–P3 sütunu ve koridorun yarısı %45 karartıldı |
| Koridoru kesen çapraz gölge | Görüntüyü çapraz kesen bir bant %50 karartıldı |

Gölgelerin kenarları 41 × 41 Gauss filtresiyle yumuşatıldı. Aşağıdaki görselde solda orijinal DSC_9405, sağda çapraz gölgeli hâli var.

![Orijinal ve çapraz gölgeli DSC_9405](golge_ornegi.jpg)

### Sonuçlar

Hücrelerde `F1 / yanlış dolu · yanlış boş` sayıları var. Geliştirme kümesinde 72 fotoğraf (432 alan), test kümesinde 29 fotoğraf (174 alan) bulunuyor.

**Geliştirme kümesi**

| Koşul | Arka plan farkı | Kenar | Birleşik |
|---|---|---|---|
| Orijinal | 0,970 / 12·0 | 0,985 / 5·1 | 0,997 / 1·0 |
| Tüm görüntü %60 karanlık | 0,958 / 17·0 | 0,985 / 6·0 | 0,997 / 0·1 |
| Tüm görüntü %130 parlak | 0,970 / 12·0 | 0,987 / 5·0 | 0,990 / 2·2 |
| Tek alana düşen gölge | 0,740 / 135·0 | 0,963 / 5·9 | 0,987 / 5·0 |
| Sağ sütunda gölge (P1–P3) | 0,617 / 238·0 | 0,971 / 4·7 | 0,893 / 46·0 |
| Koridoru kesen çapraz gölge | 0,615 / 240·0 | 0,967 / 10·3 | 0,615 / 240·0 |

**Test kümesi**

| Koşul | Arka plan farkı | Kenar | Birleşik |
|---|---|---|---|
| Orijinal | 1,000 / 0·0 | 1,000 / 0·0 | 0,994 / 0·1 |
| Tüm görüntü %60 karanlık | 0,994 / 1·0 | 1,000 / 0·0 | 0,994 / 0·1 |
| Tüm görüntü %130 parlak | 1,000 / 0·0 | 1,000 / 0·0 | 0,994 / 0·1 |
| Tek alana düşen gölge | 0,853 / 31·0 | 0,941 / 0·10 | 0,994 / 0·1 |
| Sağ sütunda gölge (P1–P3) | 0,695 / 79·0 | 0,994 / 0·1 | 1,000 / 0·0 |
| Koridoru kesen çapraz gölge | 0,682 / 84·0 | 0,904 / 18·1 | 0,682 / 84·0 |

"Orijinal" satırları [ana ölçüm tablosuyla](metrics.csv) aynı. Bu, deneyin aynı işlem zincirini kullandığını gösteriyor. Ayrıntılı değerler ve orijinale göre değişen karar sayıları [dayaniklilik.csv](dayaniklilik.csv) dosyasında.

### Ne öğrendik?

- **Bütün görüntüdeki ışık değişimi sorun değil.** Üç yöntem de %60 karanlık ve %130 parlak görüntüde orijinale yakın sonuç verdi. `prepare()` içindeki koridor medyanıyla normalize etme bu durumu karşılıyor.
- **Yerel gölge, parlaklık farkına dayanan yöntemleri bozuyor.** Arka plan farkı her gölge koşulunda gölgedeki boş alanları dolu saydı. Yanlış boş hiç yok; hatanın hepsi yanlış dolu.
- **Birleşik yöntemin zayıf noktası normalizasyon.** Koridor gölgede kalınca, normalizasyonun dayandığı koridor medyanı DSC_9405'te 167'den 46'ya düştü. Bu yüzden gölgesiz bölgeler aşırı parlatıldı ve `brighter` koşulu (fark > 58 ve görüntü referanstan parlak) neredeyse her yerde tetiklendi. Gölge koridora girmediğinde (tek alan, test kümesindeki sağ sütun) birleşik yöntem iyi kaldı.
- **Kenar yöntemi en kararlısı.** Yumuşak kenarlı gölge yeni Canny kenarı üretmediği için F1 0,90'ın üstünde kaldı. Kenar yönteminde hatalar daha çok yanlış boş yönünde: tek alan gölgesinde kontrast düşünce bazı araç kenarları kayboldu (test 10 yanlış boş).

### Sınırlılıklar

Bu bozulmalar dijital. Yönergeye göre gerçek çekimin yerine geçmez. Gerçek gölgenin kenarı keskinse Canny kenarı üretebilir. O durumda kenar yöntemi de yanlış dolu verebilir. Bu deney bunu ölçmüyor. Gerçek gölgeli maket çekimleri yapılırsa aynı betik o fotoğraflarla da çalıştırılmalı.

Olası iyileştirme: tek bir koridor medyanı yerine yerel aydınlatma kestirimi kullanmak (ör. büyük çekirdekli Gauss veya morfolojik kapamayla arka plan aydınlığını tahmin edip ona bölmek). Bu değişiklik denenmedi. Denenirse eşikler yalnızca geliştirme kümesinde seçilmeli.
