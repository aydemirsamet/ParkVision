# Deney ve teslim kayıtları

## Veri ve deney

- 101 özgün fotoğraf, 35 doluluk düzeni ve 606 park alanı etiketi.
- Geliştirme/test ayrımı: 72/29 fotoğraf; aynı doluluk düzenleri farklı kümelere alınmamıştır.
- Üç görüntü işleme yöntemine ait 303 tahmin dizisi ve karşılaştırmalı ölçümler [results/](../results/) klasöründedir.
- Ekibin son bildirimine göre uygulama kontrolü ve geliştirme kümesindeki eşik taraması yerel bilgisayarda tamamlanmıştır. Eşik taraması çıktısı yerel `results/esik_karsilastirmasi.csv` dosyasıdır; bu dosya depo incelemesinde bulunmadığı için değerleri bağımsız olarak karşılaştırılmamıştır.
- Ana deney mevcut fiziksel maket fotoğraflarıyla sınırlıdır. Işık/açı koşullarının düzen bazındaki kayıtları ve ayrı bir test çekim oturumu doğrulanmamıştır.

## Proje belgeleri

[Tam proje raporu (PDF)](ParkVision_Final_Raporu.pdf) · [Markdown raporu](../Rapor.md) · [Literatür](../Literatur.md) · [Yapay zekâ kullanım kaydı](../YapayZeka.md) · [Veri açıklaması](../data/README.md).

## Tekrarlanabilirlik

```sh
python -m pip install -r requirements.txt
python -m tools.verify
python main.py --evaluate
python -m tools.compare_thresholds
python -m unittest discover -s tests
```

Eşik taraması yalnız geliştirme kümesini kullanır. Kayıtlı deney eşikleri ve test verileri değiştirilmez.

## Teslim kayıtları

Ekip görev dağılımı [README](../README.md) dosyasındadır. [PR #2](https://github.com/aydemirsamet/ParkVision/pull/2) ve [PR #3](https://github.com/aydemirsamet/ParkVision/pull/3) Samet hesabından açılmıştır; inceleme sırasında bu PR'larda ekip üyesi inceleme kaydı veya Talha hesabından açılmış ayrı bir PR görülmemiştir. Etiket kontrol tablosu iki ekip üyesinin onay kayıtlarını içerir. Bu GitHub kayıtları tek başına ekip üyelerinin bütün çalışmalarını göstermez.

Yönergede yer alan bireysel PR ve karşılıklı inceleme, öğrenci kaynak doğrulaması, ekip büyüklüğü onayı ve `final-v1` etiketi için ayrıca ilgili kayıtlar esas alınır; incelemede bunların tamamlandığı doğrulanmamıştır.
