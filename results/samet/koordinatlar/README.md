# A3 ve A4 baskılarda P1–P6 koordinat kontrolü

ParkVision her fotoğrafı 840 × 594 piksele hizalıyor. Aynı kutuların farklı çekimlerde park çizgileriyle ne kadar örtüştüğünü kontrol etmek için 101 fotoğraftaki 606 park alanını inceledik. Her fotoğrafta en az bir alan ölçülebildi. **429 alanda iki sınır da seçilebildi.** Kalan 177 alan için puan hesaplanmadı.

## Baskı boyutlarını nasıl ayırdık?

Çekim bilgisine göre önce A3 kullanıldı ve ilk 60–70 fotoğraf bu baskıya ait. Dosya sırası [çekim zamanlarıyla](../../../data/manifest.csv) uyumlu. İlk 60 kareyi A3 grubuna aldık. Baskının değiştiği kare kesinleşmediği için sonraki 10 kareyi ayrı tuttuk. 71. kareden itibaren A4 kullanıldığını, baskının bir kez değiştiği varsayımıyla tahmin ettik. Etiketlerdeki A ve B serileri tek başına kâğıt boyutunu doğrulamıyor.

| Grup | Dosya numaraları | Fotoğraf | Ölçülebilen alan | Medyan örtüşme (IoU) |
|---|---|---:|---:|---:|
| A3 | 9341–9400 | 60 | 285/360 | 0,8963 |
| Geçiş aralığı | 9401–9410 | 10 | 43/60 | 0,8287 |
| A4 (tahmini) | 9411–9441 | 31 | 101/186 | 0,7724 |

IoU, iki alanın kesişiminin birleşimine oranıdır. Kutular tam örtüştüğünde 1 olur. Puanlar park yerinin dolu ya da boş olduğunu göstermez. Tahmini A4 grubunda ölçülebilen alan oranı daha düşük. Çekim açısı, çizgilerin görünürlüğü ve araç konumları da değiştiğinden farkı yalnızca kâğıt boyutuna bağlayamayız.

## Kutuların yeri

Sol üst köşe (0, 0). X sağa, Y aşağıya doğru artıyor. PARKVISION yazısı sağdayken P1–P3 sağda, P4–P6 solda kalıyor. Aşağıdaki değerler [SLOTS](../../../src/vision.py) içindeki dış sınırlardır. Doluluk hesabı çizgi ve stoperleri dışarıda tutmak için daha küçük bir iç bölge kullanıyor.

| Alan | Sol üst (x, y) | Sağ alt sınır (x, y) | A3 ölçüm sayısı | Tahmini A4 ölçüm sayısı |
|---|---|---|---:|---:|
| P1 | 524, 81 | 764, 225 | 46 | 17 |
| P2 | 524, 225 | 764, 369 | 53 | 14 |
| P3 | 524, 369 | 764, 513 | 55 | 23 |
| P4 | 44, 81 | 284, 225 | 37 | 26 |
| P5 | 44, 225 | 284, 369 | 42 | 13 |
| P6 | 44, 369 | 284, 513 | 52 | 8 |

## Görüntülerde neye bakıyoruz?

Sarı kutu sabit park alanını, beyaz artı kutu merkezini, turkuaz çizgi ise baskıda bulunan şeridi gösteriyor. Alan adının yanındaki sayı IoU değeri. İki sınır güvenle eşleşmediğinde `--` görünüyor.

| A3 · DSC_9355 | Tahmini A4 · DSC_9413 |
|---|---|
| ![A3 üzerinde altı kutu](DSC_9355.JPG) | ![Tahmini A4 üzerinde altı kutu](DSC_9413.JPG) |
| Altı alanda da örtüşme 0,88’in üzerinde. | P6’nın çizgilerden bulunan merkezi kutu merkezinin 21 piksel sağında ve 13 piksel yukarısında. |

### En belirgin kayma

![DSC_9347 sağ alt kutuda kayma](DSC_9347.JPG)

DSC_9347’de sağ alt köşedeki P3 en düşük örtüşmeyi verdi (0,3741). Sabit kutunun merkezi, çizgilerden bulunan merkezin yaklaşık 65 piksel sağında ve 35 piksel yukarısında. Bu karede perspektif düzeltmesinden sonra bile hizalama sorunu görülüyor. Doluluk kararı doğru çıksa bile kutunun yeri ayrıca kontrol edilmeli.

Diğer örnekler arasında [boş referans](DSC_9346.JPG), [P6 sınırının eksik kaldığı kare](DSC_9414.JPG) ve [aracın çizgiyi kapattığı kare](DSC_9435.JPG) bulunuyor.

## Ölçümü tekrarlama

Proje kökünde bağımlılıkları kurduktan sonra aşağıdaki komutları çalıştırabilirsiniz.

```sh
python -m tools.check_slots
python -m unittest discover -s tests
```

[Kontrol betiği](../../../tools/check_slots.py) kayıtlı yönleri ve varsa kayıtlı köşeleri kullanıyor. OpenCV ile yaklaşık yatay, 195–275 piksel uzunluğunda çizgi parçaları arıyor. Aralarında 2–8 piksel bulunan iki kenarın ortası çevresinden daha parlaksa burayı beyaz şerit adayı sayıyor.

Her kutunun üst ve alt sınırı için 60 pikselden yakın, kutunun merkezinden geçen düşey ekseni kesen tek birer şerit gerekiyor. Bu iki şeridin uçları ölçüm dörtgenini oluşturuyor. Kısa, kapalı veya birden fazla adayın olduğu sınırlar ölçüm dışında kalabiliyor. Bu yöntem görünür çizgilere dayalı otomatik bir kontroldür. Elle işaretlenmiş bağımsız bir koordinat seti yok.

[606 satırlık ölçüm tablosunda](olcum.csv) dx ve dy, çizgi uçlarının ortalamasından sabit kutu merkezinin çıkarılmasıyla elde edilen piksel farklarıdır. Boş hücreler ölçüm yapılamayan alanları gösterir. Medyanlar yalnızca sayısal sonuçlardan hesaplandı.
