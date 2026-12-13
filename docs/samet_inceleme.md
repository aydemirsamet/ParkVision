# Samet’in görüntü işleme kodu ile masaüstü uygulamasının uyumu

[PR #2](https://github.com/aydemirsamet/ParkVision/pull/2) üzerindeki [f3c1846 sürümünü](https://github.com/aydemirsamet/ParkVision/tree/f3c1846b4cef8225c4f31e861e7d603319c21567) Codex, Talha’nın arayüz ve ölçüm görevleri açısından inceledi. Bu rapor otomatik teknik incelemeyi kaydediyor. GitHub’da ekip üyesi onayı verilmedi.

## Önce hangi sorunlar giderilmeli?

### 1. Düz gri görüntü altı boş park yeri olarak gösterilebiliyor

[find_page ve rectify](https://github.com/aydemirsamet/ParkVision/blob/f3c1846b4cef8225c4f31e861e7d603319c21567/src/vision.py#L34-L81) düz gri bir karenin dış sınırını kâğıt olarak kabul etti. Bütün pikselleri 145 olan 840 × 594 görüntü için birleşik yöntem `000000` üretti. Bu durumda arayüz hatalı bir boşluk bilgisi verebilir.

Talha dalında hizalanmış gri görüntünün standart sapması 3’ün altındaysa analiz duruyor. Bu, tek renkli veya çok düşük kontrastlı girişler için bir kontroldür. Herhangi bir sahnenin maket olduğunu kanıtlamaz.

### 2. Fotoğrafın kopyasında P1 kararı değişebiliyordu

[Doğrulama betiği](https://github.com/aydemirsamet/ParkVision/blob/f3c1846b4cef8225c4f31e861e7d603319c21567/tools/verify.py#L56-L67) DSC_9342 için kayıtlı köşeleri kullanıyor. İlk masaüstü sürümünde dosya başka klasörden açılınca bu bilgi kayboluyordu. Aynı fotoğraf kayıtlı köşelerle `000000`, otomatik köşelerle `100000` sonucunu verdi.

[Analyzer.align](../src/occupancy.py) artık dosyanın SHA-256 özetini manifestle karşılaştırıyor. Dosyayı başka klasöre kopyalamak veya adını değiştirmek sonucu etkilemiyor. Kırpılmış ya da yeniden sıkıştırılmış bir kopya farklı dosya sayılır ve otomatik hizalanır.

### 3. Dört köşe kontrolü bazı geçersiz girişleri kabul ediyordu

[Eski köşe kontrolü](https://github.com/aydemirsamet/ParkVision/blob/f3c1846b4cef8225c4f31e861e7d603319c21567/src/vision.py#L69-L78) dört noktanın sayısına ve alana bakıyordu. Sağ üst köşeyi iki kez vermek veya ilk noktayı (-1, 0) seçmek dönüşümü durdurmadı. Talha dalında elle girilen köşeler 0–1 aralığında olmalı ve sol üst, sağ üst, sağ alt, sol alt sırasıyla dışbükey bir dörtgen oluşturmalı. Tekrarlanan, ters sıralanmış ve içbükey örnekler için test eklendi.

## P2 neden farklı görünüyor?

![DSC_9435 için üç yöntemin P2 kararı farklı](yontem_farki.png)

[DSC_9435](../data/raw/DSC_9435.JPG) karesinde bir araç iki alanı kullanılamaz hâle getiriyor. P2’nin etiketi dolu. [Kayıtlı eşiklerle](../data/config.json) sonuçlar şöyle.

| Yöntem | P2 maskesindeki işaretli piksel oranı | Eşik | Karar |
|---|---:|---:|---|
| Arka plan farkı | %9,77 | %6 | Dolu |
| Kenar | %3,49 | %2 | Dolu |
| Birleşik | %11,25 | %12,5 | Boş |

Arayüz artık bu ayrılığı gösteriyor. Uyarı seçili kararı değiştirmiyor. Test fotoğrafına uyacak şekilde eşik değiştirilmedi. [Koordinat raporundaki](../results/samet/koordinatlar/README.md) DSC_9347 P3 kayması da açık bir sınırlama. Kutu konumu ve doluluk kararı ayrı değerlendirilmelidir.

## Tekrar kontrol

Samet dalında 5 test geçti. Talha dalında 20 test geçti. İki dalın 101 fotoğraf × 3 yöntem için ürettiği 303 tahmin aynı. Bu karşılaştırma önceki sonuçların korunduğunu gösteriyor. Yeni çekimlerdeki başarı ayrıca ölçülmeli.

```sh
python -m unittest discover -s tests
python main.py --evaluate
```

[Ek testler](../tests/test_integration.py) · [Karar tablosu](../results/talha/predictions.csv) · [Kullanım kılavuzu](kullanim_kilavuzu.md)
