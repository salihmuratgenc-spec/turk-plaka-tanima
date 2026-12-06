# YOLOv8 ve TrOCR ile Türk Plaka Tanıma Sistemi

## Proje tanımı

Bu projenin amacı, araç fotoğraflarında bulunan Türk plakalarını otomatik olarak tespit eden ve plaka metnini üreten, yalnızca yazılımdan oluşan bir sistem geliştirmektir. Sistemin ilk aşamasında YOLOv8 modeli kullanılarak araç fotoğrafındaki plaka bölgesi tespit edilip kırpılacak, ikinci aşamasında ise TrOCR modeli kullanılarak plaka üzerindeki karakterler okunacaktır. Sistemin girdisi araç fotoğrafı, çıktısı plaka metni olacak ve her iki aşamanın başarısı eğitimden bağımsız bir test veri seti üzerinde ayrı ayrı değerlendirilecektir.

## Blok şema

```text
Görüntü → YOLOv8 tespit → Plaka kırpma → TrOCR okuma → Plaka metni
```

## Başarı ölçütleri

| Aşama | Ölçüt | Nasıl hesaplanır? | Hedef değer |
|---|---|---|---|
| Plaka tespiti (YOLOv8) | mAP@0.5 | IoU eşiği 0.5 alınarak sınıfların AP değerlerinin ortalaması hesaplanır. | ___ |
| Plaka okuma (TrOCR) | Tam plaka eşleşme oranı | (Tamamen doğru okunan plaka sayısı / Toplam test plakası sayısı) × 100 | ___ |
| Plaka okuma (TrOCR) | Karakter hata oranı (CER) | (Karakter değiştirme, silme ve ekleme hatalarının toplamı / Referans metinlerdeki toplam karakter sayısı) × 100 | ___ |

## Kapsam dışı durumlar

- Canlı kamera, video üzerinden plaka tanıma ve gerçek zamanlı araç takibi.
- Yabancı ülkelere ait plakaların tanınması.
- Tamamen kapalı, aşırı bulanık veya okunamayacak derecede hasarlı plakaların tanınması.

## Açık sorular

- Türk plakalarına ait etiketli görüntüler hangi kaynaktan temin edilecek ve kaç görüntü kullanılacak?
- YOLOv8 ve TrOCR için hazır eğitilmiş ağırlıklar mı kullanılacak, yoksa yeniden eğitim veya ince ayar mı yapılacak?
- Eğitim, doğrulama ve bağımsız test veri setleri nasıl ayrılacak?

## Veri

- Kaynak: ___
- Görüntü sayısı: ___
- Etiket biçimi: ___

## Klasör yapısı

```text
turk-plaka-tanima/
├── data/
├── src/
├── notebooks/
├── results/
└── README.md
```

- `data/`: Projede kullanılacak görüntüleri ve etiketleri içerir.
- `src/`: Plaka tespiti, kırpma, okuma ve değerlendirme işlemlerine ait Python kodlarını içerir.
- `notebooks/`: Model eğitimi, deneyler ve veri incelemesi için kullanılacak çalışma defterlerini içerir.
- `results/`: Test çıktılarının, başarı ölçümlerinin ve grafiklerin saklanacağı klasördür.

## Sonraki adım: Benzer çalışmalar (literatür araştırması)

- [ ] YOLOv8 ile plaka tespiti yapan çalışmaları incele; kullanılan veri setlerini, etiketleri ve mAP@0.5 sonuçlarını not et.
- [ ] TrOCR ile plaka veya karakter tanıma yapan çalışmaları incele; ön işleme, eğitim yöntemleri, tam eşleşme ve CER ölçütlerini not et.
- [ ] İncelenen çalışmaların yöntemlerini, veri kaynaklarını ve sınırlılıklarını karşılaştır; projeye uygun yaklaşımı gerekçesiyle belirle ve doğrulanabilir kaynakları kaydet.

## Literatür taraması (Adım 2/7)

Bu bölümde beş akademik çalışmanın yayıncı sayfalarındaki özetleri incelenmiştir. [5] için Türk plaka odağı ayrıca yayıncı sayfasındaki giriş bölümünde doğrulanmıştır. Sayısal değerler makalelerin kendi bildirdiği sonuçlardır; projemizin test çıktıları değildir. Özette verilmeyen sayılar ___ olarak bırakılmıştır.

| Çalışma | Yöntem | Veri | Sonuç (sayısal) | Benim projemden farkı |
|---|---|---|---|---|
| Saitov ve Filchenkov (2023) [1] | YOLOv8 + TrOCR | BDT ülkeleri ve farklı bölgelerin plakaları; görüntü sayısı: ___ | mAP@0.5: %98,3; CER: ___ | Benim projem Türk plakalarına odaklanacaktır. |
| Serttaş ve Gül (2025) [2] | YOLOv8 + EasyOCR | Roboflow ile oluşturulan Türk plaka veri seti; görüntü sayısı: ___ | 25 epokta bildirilen doğruluk: %99 | EasyOCR yerine TrOCR kullanılacaktır. |
| Arslan vd. (2024) [3] | YOLOv8 + blok tabanlı karakter sınıflandırma | Türk plakaları ve karakter özellikleri veri seti; görüntü sayısı: ___ | mAP: %98,9 (IoU eşiği özette belirtilmemiştir); genel tanıma doğruluğu: %97,3 | Karakterler ayrı bloklara bölünmeden TrOCR ile okunacaktır. |
| García-Herrera vd. (2026) [4] | YOLOv11 + TrOCR, ince ayar | İnce ayar için 651 özel plaka görüntüsü | CER: %46,05 → %25,76 | YOLOv11 yerine YOLOv8 kullanılacak ve Türk plakalarına odaklanılacaktır. |
| Ebrahimishadman ve Souri (2026) [5] | YOLOv8 + PaddleOCR, kural tabanlı normalizasyon | Kırpılmış plaka görüntüleri ve otopark senaryosu; görüntü sayısı: ___ | Uçtan uca tam eşleşme: %83,5; karakter doğruluğu: %94,83 | TrOCR kullanılacak; IoT ve fiziksel otopark donanımı bulunmayacaktır. |

Farklı veri setleri, deney koşulları ve ölçütler nedeniyle sonuçlar doğrudan bir başarı sıralaması olarak yorumlanmamalıdır. Özellikle [2] çalışmasının özetinde doğruluğun kesin tanımı ve [3] çalışmasının özetinde mAP için IoU eşiği verilmemiştir.

### Rapor için literatür özeti

Saitov ve Filchenkov [1], YOLOv8 ile TrOCR'yi birleştirerek çok bölgeli plaka tanıma sisteminde iki aşamalı yaklaşımın uygulanabilirliğini göstermiştir. Serttaş ve Gül [2], Türk plakaları için YOLOv8 ve EasyOCR tabanlı bir tanıma ve görselleştirme sistemi geliştirmiştir. Arslan ve arkadaşları [3], harf ve rakamları ayrı bloklarda sınıflandırarak Türk plaka tanıma başarısını artırmayı amaçlamıştır. García-Herrera ve arkadaşları [4], TrOCR'nin plaka görüntüleriyle ince ayarının karakter hata oranını azaltabildiğini raporlamıştır. Ebrahimishadman ve Souri [5], YOLOv8 ve PaddleOCR yaklaşımının akıllı otopark uygulamasında kullanılabilirliğini incelemiştir.

### Projemin farkı

Bu proje, Türk araç plakalarına odaklanan, YOLOv8 ile plaka tespiti ve TrOCR ile karakter okuması yapan, canlı kamera veya özel donanım gerektirmeyen fotoğraf tabanlı bir yazılım geliştirmeyi amaçlamaktadır. Tespit ve okuma aşamalarının başarıları eğitimden bağımsız bir test setinde sırasıyla mAP@0.5, tam plaka eşleşme oranı ve CER ile ayrı ayrı değerlendirilecektir.

Bu farklar projenin kapsamını ve değerlendirme planını açıklar; literatürde ilk kez yapıldığı veya daha yüksek başarı sağladığı iddia edilmemektedir.

### Kaynakça (IEEE)

[1] I. Saitov and A. Filchenkov, “CIS Multilingual License Plate Detection and Recognition Based on Convolutional and Transformer Neural Networks,” *Procedia Computer Science*, vol. 229, pp. 149–157, 2023, doi: [10.1016/j.procs.2023.12.016](https://doi.org/10.1016/j.procs.2023.12.016).

[2] E. Serttaş and F. Gül, “YOLO V8 Algoritması ile Otomatik Plaka Tanıma ve Görselleştirme Sistemi,” *Bilişim Teknolojileri Dergisi*, vol. 18, no. 1, pp. 1–10, 2025, doi: [10.17671/gazibtd.1506041](https://doi.org/10.17671/gazibtd.1506041).

[3] G. Arslan, F. Aydemir, and S. Arslan, “Enhanced license plate recognition using deep learning and block-based approach,” *Journal of Scientific Reports-A*, no. 58, pp. 57–82, 2024, doi: [10.59313/jsr-a.1505302](https://doi.org/10.59313/jsr-a.1505302).

[4] M. A. García-Herrera, B. Hernández-Ocaña, J. Hernández-Torruco, and O. Chávez-Bosquez, “Fine-Tuning TrOCR for Automatic Number Plate Recognition: A YOLOv11-Based Comparison with Tesseract and EasyOCR,” *International Journal of Combinatorial Optimization Problems and Informatics*, vol. 17, no. 4, pp. 57–73, 2026, doi: [10.61467/2007.1558.2026.v17i4.1294](https://doi.org/10.61467/2007.1558.2026.v17i4.1294).

[5] M. Ebrahimishadman and A. Souri, “Edge-Optimized Automatic Number Plate Recognition for IoT-Based Smart Parking Using YOLOv8,” *Computers, Materials & Continua*, vol. 88, no. 3, 2026, doi: [10.32604/cmc.2026.084246](https://doi.org/10.32604/cmc.2026.084246).
