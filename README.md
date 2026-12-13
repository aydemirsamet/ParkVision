# ParkVision

Python ve OpenCV ile geliştirilen masaüstü otopark doluluk tespit sistemi. Dijital Görüntü İşleme dersi kapsamında fiziksel maket üzerindeki altı park alanının doluluk durumunun belirlenmesi amaçlanmaktadır.

## Yöntem

Görüntü hizalama ve perspektif dönüşümü, Lab renk uzayı, Gaussian filtreleme, referans görüntü farkı, Canny kenar tespiti ve morfolojik işlemler. Doluluk tespiti klasik görüntü işleme yöntemlerine dayanır; eğitilmiş model kullanılmaz.

## Veri seti

101 maket fotoğrafı, 606 park alanı etiketi ve 35 farklı doluluk düzeni. Geliştirme kümesi 72, test kümesi 29 fotoğraftan oluşur. Veri biçimi ve hazırlama komutları için [veri seti açıklaması](data/README.md) bölümüne bakınız.

## Kurulum

```sh
python -m pip install -r requirements.txt
```

## Çalışma dalı

`samet-image-processing`: görüntü ön işleme ve veri hazırlama bileşenleri.

| Konum | İçerik |
|---|---|
| src/vision.py | Görüntü işleme fonksiyonları |
| tools/resize.py | Görüntü boyutlandırma |
| data/ | Etiketler ve yapılandırma |
| requirements.txt | Python bağımlılıkları |

## Proje ekibi

| Ekip üyesi | Sorumluluk alanı |
|---|---|
| Samet Aydemir (@aydemirsamet) | Veri seti hazırlığı, görüntü ön işleme, perspektif düzeltme ve referans görüntü farkı |
| Talha Bektaş (@talha03bektas) | Kenar tespiti ve morfoloji deneyleri, doluluk kararı, masaüstü arayüzü ve performans değerlendirmesi |

İş bölümü, ortak proje deposunda ayrı çalışma dalları ve karşılıklı kod incelemesi üzerinden yürütülür. Tabloda görev dağılımı yer almaktadır; bireysel uygulama katkıları ilgili commit ve pull request kayıtlarıyla belgelenir.

## Veri ve görüntü işleme kontrolü

Kurulumdan sonra proje kökünde `python -m tools.verify` çalıştırın.
[Deney sonuçları ve örnek görüntüler](results/samet/README.md)
