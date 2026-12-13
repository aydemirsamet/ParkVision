# Yapay zekâ kullanım kaydı

**Tarih:** 13.12.2026  
**Araç:** ChatGPT (GPT-6.2)

## Geliştirme süreci

Proje ekibinin fiziksel otopark maketi üzerinde çektiği 101 fotoğraf veri setinin temelini oluşturur. Geliştirme sürecinde veri hazırlama ve etiketleme, OpenCV kaynak kodlarının oluşturulması, arayüz, deneylerin hazırlanması, literatür ve dokümantasyon çalışmalarında ChatGPT desteği alınmıştır.

Uygulama perspektif dönüşümü, renk uzayı dönüşümü, arka plan farkı, Canny ve morfolojik işlemler gibi klasik görüntü işleme yöntemleriyle çalışır. Doluluk tespitinde yapay zekâ modeli kullanılmaz.

## Deney ve kontrol

V1.1 paketinde 72 geliştirme ve 29 test görüntüsüyle yürütülen deneyde birleşik yöntem 173/174 doğru karar, 0,9912 F1 ve 0,0345 MAE sonucunu vermiştir. Altı otomatik test ve CLI örneği çalıştırılmıştır; Windows arayüzü ve canlı kamera bu testlerin kapsamında değildir.

101 fotoğrafın 606 etiketi araç desteğiyle tekrar incelenmiştir. Literatür desteği bibliyografik kayıtlar ve erişilebilen özet/metin parçalarına dayanmaktadır.

## GitHub aktarımı

Başlangıç kodları ve veri kayıtlarının depoya aktarımında ChatGPT desteği kullanılmıştır.

- Görüntü işleme: `082615b022cf8a7e28b7728c6ebc88c067e38607`
- Veri etiketleri: `2b0a83bfb36a2d3afe64d9aa93523a3e626cc9ec`

Bireysel geliştirme ve ekip içi kod incelemeleri ilgili commit ve pull request kayıtları üzerinden belgelenir.

## Samet dalının doğrulanması

Codex, tools/verify.py betiğini hazırladı, depodaki görüntülerle çalıştırdı ve sonuçları results/samet altında belgeledi. Bu otomatik çalışma ekip arkadaşının kod incelemesi veya öğrencinin bağımsız katkısı olarak sayılmamalıdır.
