# Final teslim kontrolü

13 Aralık 2026 — ChatGPT destekli inceleme. Bu dosya tamamlanmamış çalışmaları tamamlanmış göstermez.

- [x] 101 kayıtlı görüntü dosyası ve 35 düzen, 72/29 ayrımı; düzen çakışması yok.
- [x] 303 kayıtlı tahmin dizisinin metriklerini yeniden hesaplama.
- [x] Literatur.md ve Rapor.md taslaklarını hazırlama.
- [ ] Kaynakları iki öğrencinin okuyup doğrulaması.
- [ ] En az 20 düzen için üç gerçek ışık/açı koşulunun kanıtlanması.
- [ ] Ayrı yeni test çekimi: yeni düzen, tarih, koşul, gerçek etiket, çekim oturumu.
- [ ] Gölge ve çizgi ihlali senaryolarının ölçülmesi.
- [ ] Eşik karşılaştırmasını yalnız geliştirme verisiyle tekrarlama.
- [ ] Her öğrencinin kendi hesabıyla gerçek görüntü işleme katkısı ve PR; diğer öğrencinin gerçek kod incelemesi.
- [ ] İki kişilik ekip için öğretim elemanı onayının doğrulanması.
- [ ] Temiz kurulum ve otomatik testler.
- [ ] PDF raporunun doğrulanmış yeni sonuçlarla güncellenmesi.
- [ ] Ana dal son sürümünde final-v1 etiketi; commit kimliği teslimi.

## Çekim kayıt planı
Mevcut üç veya daha fazla kareli 13 doluluk düzeninin gerçekten farklı koşullarda çekildiği doğrulanmalı. Bu doğrulanırsa en az 7 diğer düzen için eksik üçüncü koşul çekilebilir; aksi halde eksik koşul sayısına göre ek çekim gerekir. Her dosya için tarih, oturum, baskı, ışık, açı, P1–P6 etiketleri ve kontrol eden kişi kaydedilmeli. Aynı düzen geliştirme/test arasında taşınmamalı. Yeni bağımsız test için geliştirmede olmayan düzenler kullanılmalı ve eşikler sabitlenmeli. Boş test sahnesi önceki boş referansla aynı düzen sayıldığından ayrı bir negatif kontrol olarak ayrıca raporlanabilir.

## Komutlar
```sh
python -m pip install -r requirements.txt
python -m tools.verify
python main.py --evaluate
python -m unittest discover -s tests
```

## Ekibin son bildirimi

Öğrenci, uygulamanın kendi bilgisayarlarında son kez çalıştırıldığını ve mevcut fiziksel fotoğraf setiyle devam edileceğini bildirdi. Yeni fotoğraf istenmeyecek; üç koşulun her düzen için belgelendirilmesi ve bağımsız yeni çekim oturumu doğrulanmamış sınırlılıklar olarak kalır. Yeni eşik taramasının çalıştırıldığı ya da 20 otomatik testin bu son oturumda geçtiği ayrıca doğrulanmadı. 23 sayfalık PDF rapor ekip tarafından ayrıca hazırlanmıştır; Rapor.md bu raporun depo içindeki özetidir.
