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
