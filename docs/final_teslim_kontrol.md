# Deney ve teslim kayıtları

## Veri ve deney

- 101 özgün fotoğraf, 35 doluluk düzeni ve 606 park alanı etiketi.
- Geliştirme/test ayrımı: 72/29 fotoğraf; aynı doluluk düzenleri farklı kümelere alınmamıştır.
- Üç görüntü işleme yöntemine ait 303 tahmin dizisi ve karşılaştırmalı ölçümler [results/](../results/) klasöründedir.
- Uygulama kontrolü ve geliştirme kümesindeki eşik taraması ekip tarafından yerel bilgisayarda tamamlanmıştır (ekip bildirimi). Eşik taramasının CSV çıktısı henüz depoya eklenmemiştir.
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

Ekip üyelerinin bireysel kod katkıları ve karşılıklı PR incelemeleri GitHub üzerinden belgelenir. Mevcut inceleme kayıtları ve bireysel Talha kod katkısı henüz tamamlanmış olarak doğrulanmamıştır. İki kişilik ekip için öğretim elemanı onayı, kaynakların öğrencilerce doğrulanması ve final sürüm etiketi açık teslim koşullarıdır.
