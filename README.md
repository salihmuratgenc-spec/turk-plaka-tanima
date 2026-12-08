# YOLOv8 ve TrOCR ile Türk Plaka Tanıma Sistemi

## Proje tanımı

Bu projenin amacı, araç fotoğraflarında bulunan Türk plakalarını otomatik olarak tespit eden ve plaka metnini üreten, yalnızca yazılımdan oluşan bir sistem geliştirmektir. Sistemin ilk aşamasında YOLOv8 modeli kullanılarak araç fotoğrafındaki plaka bölgesi tespit edilip kırpılacak, ikinci aşamasında ise TrOCR modeli kullanılarak plaka üzerindeki karakterler okunacaktır. Sistemin girdisi araç fotoğrafı, çıktısı plaka metni olacak ve her iki aşamanın başarısı eğitimden bağımsız bir test veri seti üzerinde ayrı ayrı değerlendirilecektir.

## Hedef sistemin blok şeması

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

- Veri setinin kullanım ve yeniden paylaşım izni nedir?
- Referans plaka metinleri bağımsız test kümesi için nasıl hazırlanacak?
- Aynı araca ait farklı çekimlerin veri kümeleri arasında sızıntı oluşturması nasıl önlenecek?

## Veri

- Kaynak: [Kaggle – Turkish License Plate Dataset](https://www.kaggle.com/datasets/smaildurcan/turkish-license-plate-dataset); kullanım izni: ___ (doğrulanmadı).
- 1.955 görüntü indirildi; 9 birebir tekrar ve 6 geçersiz görüntü/etiket dışlandı; 1.940 görüntü kabul edildi.
- Etiket biçimi: YOLO `.txt`, sınıf 0, normalize kutu merkezi ve genişlik/yükseklik. Toplu gerçek plaka metni etiketi bulunması doğrulanmamıştır; OCR testi için 20 plakanın referans metni elle hazırlanmıştır ve özel Drive’da tutulur.

## Planlanan teslim klasör yapısı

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

## Literatür araştırması kontrol listesi

- [x] YOLOv8 ile plaka tespiti yapan çalışmaları incele; kullanılan veri setlerini, etiketleri ve mAP@0.5 sonuçlarını not et.
- [x] TrOCR ile plaka veya karakter tanıma yapan çalışmaları incele; ön işleme, eğitim yöntemleri, tam eşleşme ve CER ölçütlerini not et.
- [x] İncelenen çalışmaların yöntemlerini, veri kaynaklarını ve sınırlılıklarını karşılaştır; projeye uygun yaklaşımı gerekçesiyle belirle ve doğrulanabilir kaynakları kaydet.

## Literatür taraması (Adım 2/7)

Bu bölüm önceki literatür taslağından korunmuştur; Adım 4 kapsamında kaynaklar yeniden doğrulanmamıştır. Beş akademik çalışmanın yayıncı sayfalarındaki özetleri önceki aşamada incelenmiştir. [5] için Türk plaka odağı ayrıca yayıncı sayfasındaki giriş bölümünde doğrulanmıştır. Sayısal değerler makalelerin kendi bildirdiği sonuçlardır; projemizin test çıktıları değildir. Özette verilmeyen sayılar ___ olarak bırakılmıştır.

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

## Adım 3/7 – Sistem tasarımı (güncel)

Önceki arşivde YOLOv8 + EasyOCR, Flask ve SQLite bileşenleri vardır. Daha sonra sağlanan orijinal `plaka_tanıma_claud.ipynb` defteri TrOCR V11 ve yedek OCR yöntemlerini de içerir. Yeni Colab prototipinde yalnız YOLOv8 ve TrOCR kullanılmış, yedek EasyOCR/PaddleOCR devre dışı bırakılmıştır. Flask/SQLite bu deneyde çalıştırılmamıştır.

```text
Araç fotoğrafı → YOLOv8n tespit → plaka kırpma
→ HSV mavi şerit ayırma → gri ton / 3x büyütme / CLAHE
→ TrOCR → metin normalizasyonu → plaka metni
```

Önceki tasarım görseli (arşiv sürümü ve hedef uyarlama): [blok_sema.png](blok_sema.png). Düzenlenebilir çizim: [blok_sema.drawio](blok_sema.drawio). Bu eski çizim önceki EasyOCR/arayüz tasarımını da içerir; güncel prototipin akışı yukarıdaki metin şemasıdır.

| Blok | Girdi | Görev | Çıktı |
|---|---|---|---|
| 1 | Fotoğraf | Görüntüyü al | RGB/BGR görüntü |
| 2 | Görüntü | YOLOv8n ile plaka tespiti | Kutu ve güven |
| 3 | Görüntü ve kutu | Plaka bölgesini kırp | Plaka görüntüsü |
| 4 | Plaka görüntüsü | HSV şerit ayırma, gri ton, büyütme, CLAHE | İyileştirilmiş görüntü |
| 5 | RGB görüntü | TrOCR ile metin üret | Ham metin |
| 6 | Ham metin | Büyük harf ve alfasayısal normalizasyon | Plaka metni |
| 7 | Metin ve görüntü | Sonucu göster ve Drive'a kaydet | Metin ve sonuç dosyası |
### Güncel sistem blok şeması

![YOLOv8 ve TrOCR sistem blok şeması](blok_sema_guncel.png)

[Düzenlenebilir blok şema](blok_sema_guncel.drawio)

## Adım 4/7 – Kurulum ve ilk çıktı

### Veri / bileşen tablosu

| Veri veya bileşen | Kaynak ve kullanım izni | Sayı / durum | Kütüphane ve sürüm |
|---|---|---|---|
| Araç görüntüsü ve YOLO kutu etiketleri | Kaggle, yukarıdaki bağlantı; izin ___ | Elde; 1.940 geçerli çift | Ultralytics 8.4.14 |
| Eğitim / doğrulama / test | Hazırlanan Kaggle verisi; izin ___ | Elde; 1.358 / 291 / 291 | Python 3.13.18 |
| Kırpılmış plaka görüntüsü | Model çıktısı; izin ___ | Elde; ilk başarılı okuma örneği 1 | OpenCV 4.14.0 |
| Referans plaka metinleri | Görselden kontrol; toplu kaynak ___ | Elde; ilk prototipte 1 örnek, ayrı OCR testinde 20 elle hazırlanmış referans | Transformers ___ |
| YOLOv8n ağırlığı | Kendi deneme ve asıl eğitimimiz | Elde; 3 epoch CPU denemesi ve 16 epoch asıl eğitim ağırlıkları | PyTorch 2.14.1+cpu (ilk CPU denemesi) |
| TrOCR ağırlığı | microsoft/trocr-base-printed; model kullanım şartı ___ | İndirildi ve çalıştırıldı | Transformers ve sentencepiece; kesin sürümler ___ |

Veri hazırlığı: seed 42 ile %70/%15/%15 ayrım yapıldı. SHA256 ile birebir tekrarlar kaldırıldı; aynı araç grupları henüz denetlenmedi. 386 görüntünün EXIF yönü düzeltildi (269/55/62); kalan EXIF yön etiketi 0. Kutular örnekler üzerinde kontrol edildi, tüm etiketler tek tek doğrulanmadı. Bazı JPEG dosyaları eğitimde Ultralytics tarafından otomatik onarıldı; ayrıca kontrol edilecek.

### Kurulum ve yeniden çalıştırma (Google Colab)

1. `Plaka_Adim4_Prototip.ipynb` dosyasını [Google Colab](https://colab.research.google.com/) üzerinde açın. CPU ile deneme çalışabilir; GPU zorunlu değildir.
2. İlk hücrelerle kendi Google Drive hesabınızı bağlayın ve kütüphaneleri kurun. Çalıştırılan denemede Python 3.13.18, Ultralytics 8.4.14, PyTorch 2.14.1+cpu ve OpenCV 4.14.0 kullanılmıştır. Colab'ın sürümleri değişebilir; kurulumda gerçek sürümleri not edin.
3. `MyDrive/Turk_Plaka_Tanima/hazir_yolo_veri.zip` yedeğini geri yükleyin. Yedek yoksa `Plaka_Veri_Hazirlama.ipynb` defterinden yeni veri hazırlayın, yeni arşiv yolunu prototip defterine girin.
4. Drive'daki `cpu_deneme/weights/best.pt` modelini yükleyin. Yoksa defter 3 epoch deneme eğitimini ayrı klasöre yapar.
5. TrOCR modelini indirip örnek doğrulama fotoğrafında tespit, kırpma, ön işleme ve okuma işlemlerini çalıştırın. Sonuçlar özel Drive klasörüne kaydedilir.

Düzenlenen defterler, çalıştırılmış öğrenci kodlarından oluşturulmuştur; yeniden uçtan uca çalıştırılmamıştır. Özgün çalıştırmanın çıktıları öğrencinin orijinal defterinde korunur. Windows üzerinde yerel çalışma bu aşamada doğrulanmamıştır; Colab kullanımının ders şartını karşılaması öğretim elemanından teyit edilmelidir.

### İlk gerçek çıktı (7 Aralık 2026)

- CPU deneme eğitimi: YOLOv8n, 3 epoch, imgsz 320, batch 4, fraction 0.15; seed 42.
- 291 doğrulama görüntüsü ve 314 etiketlenmiş plaka üzerinden mAP@0.5 %92,4; mAP@0.5:0.95 %60,3; precision %94,1; recall %85,9.
- `val_000002.jpg` üzerinde 1 plaka tespit edildi; güven %48,26 (conf 0.25). TrOCR ilk denemede bir fazla karakter üretti. Ön işleme sonrasında tek örnekte tam eşleşme sağlandı; CER %12,5 → %0.
- Ayrıntılı kayıt: [Ilk_Cikti.md](Ilk_Cikti.md). Gerçek plaka metni ve görüntüsü izin doğrulanmadığı için bu herkese açık depoya eklenmemiştir.
- Eski orijinal Colab defterindeki 30 epoch deneyinde ayrı 391 doğrulama görüntüsü üzerinde mAP@0.5 %99,2; mAP@0.5:0.95 %87,8; precision %99,3; recall %97,8 kayıtlıdır. Eski ağırlık bu hesapta bulunamamıştır. Yeni deneme ile doğrudan karşılaştırılamaz.

### Adım 5 ve 6 – Gerçekleşen çalışmalar

- İlk uçtan uca prototip 3 epoch deneme modeliyle çalıştırıldı (Adım 5).
- Asıl YOLOv8n eğitimi 30 epoch olarak planlandı; Colab bağlantısı kesildiğinden 16 epoch tamamlandı. Kaydedilen en iyi model (`best.pt`) kullanıldı.
- Ayrılmış 291 test görüntüsünde plaka tespiti ölçüldü; TrOCR ayrıca gerçek kutulardan kırpılan 20 plakada değerlendirildi (Adım 6).
- Önceden sayısal hedef belirlenmediğinden hedefe uzaklık hesaplanmadı. Aynı araçların farklı kümelerde bulunması, daha geniş OCR testi ve uçtan uca genel doğruluk ölçümü açık konulardır.

Veri ve ağırlıklar özel Drive'da tutulur. Kamuya açık depoya gizli anahtar, veri seti, gerçek plaka fotoğrafı veya özel çıktı yüklenmez. Önceki literatür kaynakları bu güncellemede yeniden araştırılmamıştır.

## Adım 5/7 – İlk Çalışan Sürüm

YOLOv8n ve TrOCR modelleri birleştirilerek araç fotoğrafından plaka metni üreten uçtan uca yazılım prototipi geliştirilmiştir. Sistem; görüntünün alınması, plaka tespiti, kırpma, görüntü iyileştirme, karakter okuma ve sonuç kaydetme işlemlerini tek çalıştırmada gerçekleştirmektedir.

### İlk çalışma sonuçları

| Ölçüt | Sonuç |
|---|---:|
| Girdi görüntüsü | val_000002.jpg |
| Tespit edilen plaka sayısı | 1 |
| Boş olmayan OCR çıktı sayısı | 1 |
| Plaka tespit güveni | %48,26 |
| Okunan karakter sayısı | 8 |
| Çalışma durumu | Başarılı |

### Bilinen sınırlılıklar

İlk prototip 3 epoch eğitilmiş YOLOv8n deneme modeliyle çalıştırılmıştır. Sonuçlar tek bir doğrulama görüntüsüne aittir ve sistemin genel doğruluk oranını temsil etmez. Çıktı dosyası otomatik tam eşleşme ve CER hesaplaması içermemektedir. Önceden sayısal hedef belirlenmediği için hedefe uzaklık hesaplanmamıştır. Bağımsız test sonuçları Adım 6 bölümünde sunulmuştur.

### İlgili dosyalar

- [İlk çalışan sistem kodu](Plaka_Adim5_Ilk_Surum%20%281%29.py)
- [İlk çalışma sonucu](Adim5_Sonuc.txt)
- [Çalışma ekran görüntüsü](Adim5_Ekran_Goruntusu.png)

## Adım 6/7 – Ölçüm ve Doğrulama

### Ölçüm planı

YOLOv8n modeli ayrılmış 291 test görüntüsü ve 303 etiketlenmiş plaka üzerinde, CPU ortamında `imgsz=640`, `batch=4` ile değerlendirilmiştir. TrOCR modeli ise test kümesindeki kutulardan seed 42 ile rastgele seçilmiş ve referans metinleri elle hazırlanmış 20 gerçek plaka kırpımı üzerinde değerlendirilmiştir. OCR değerlendirmesinde tespit modelinin tahmin kutuları değil gerçek etiket kutuları kullanılmıştır. Ölçümler tekrarlı eğitim deneyleri değil, ayrılmış test verisi üzerinde yapılan değerlendirmelerdir.

### Test sonuçları

| Başarı ölçütü | Ölçülen sonuç |
|---|---:|
| Toplam veri seti | 1940 görüntü |
| Eğitim görüntüsü | 1358 |
| Doğrulama görüntüsü | 291 |
| Test görüntüsü | 291 |
| Tamamlanan epoch | 16 |
| Precision | %98,3261 |
| Recall | %97,3597 |
| F1 skoru | %97,8405 |
| mAP@0.5 | %98,8048 |
| mAP@0.5:0.95 | %84,5773 |
| TrOCR test örneği | 20 |
| Doğru okunan plaka | 20 |
| Yanlış okunan plaka | 0 |
| TrOCR tam eşleşme oranı | %100 |
| Karakter hata oranı (CER) | %0 |
| CER standart sapması | 0,00 |

### Bulgular ve değerlendirme

YOLOv8n modeli plaka tespitinde %98,8048 mAP@0.5 başarısına ulaşmıştır. Eğitim, Google Colab bağlantı problemi nedeniyle planlanan 30 epoch yerine 16 epoch sonunda kesilmiştir. TrOCR modeli, gerçek etiketlerden kırpılmış 20 plakanın tamamını doğru okuyarak %0 karakter hata oranı elde etmiştir. Sonuçlar geliştirilen yöntemin test edilen örneklerde başarılı olduğunu göstermektedir. OCR örnek sayısının sınırlı olması ve uçtan uca sistem doğruluğunun ayrıca ölçülmemesi çalışmanın sınırlılıklarıdır.

### Hedef karşılaştırması

Önceden sayısal hedef değerleri belirlenmediğinden hedefe uzaklık hesaplanmamıştır. Ölçülen gerçek sonuçlar yukarıdaki tabloda sunulmuştur.

### Ölçüm dosyaları

- [YOLOv8 test sonuçları](Adim6_Tespit_Sonuclari.csv)
- [TrOCR test sonuçları](Adim6_OCR_Test_Sonuclari.csv)


### Ham ölçüm verileri ve istatistiksel değerlendirme

YOLOv8n modelinin 291 test görüntüsü üzerinde ürettiği ham tahmin kayıtları CSV biçiminde birleştirilmiştir.

| Ölçüt | Sonuç |
|---|---:|
| Test görüntüsü sayısı | 291 |
| Ham tahmin kaydı | 1159 |
| Eksik veri | 0 |
| Ortalama tespit güveni | %23,9281 |
| Tespit güveni standart sapması | 37,3221 yüzde puan |
| En yüksek tespit güveni | %92,4730 |
| En düşük tespit güveni | %0,1001 |
| TrOCR örnek başına CER ortalaması | %0 |
| TrOCR CER standart sapması | 0,00 |

Ham tahmin kayıtları düşük güvenli adayları da içermektedir. Ortalama tespit güveni, modelin doğruluk oranı değildir. Ham tahmin dosyası tek başına mAP değerinin yeniden hesaplanması için yeterli değildir; gerçek kutu etiketleri de gereklidir. Standart sapmalar anakütle standart sapması yöntemiyle hesaplanmıştır.

[YOLOv8 ham tespit verileri](Adim6_Ham_Tespit_Verileri.csv)

[TrOCR örnek bazlı ölçüm verileri](Adim6_OCR_Test_Sonuclari.csv)

[Ölçüm ve doğrulama kodu](Plaka_Adim6_Olcum.ipynb)


### Asıl model ve ölçümlerin yeniden çalıştırılması

Asıl eğitimde kullanılan ve test edilen model, ilk prototipin CPU deneme modelinden farklıdır. Öğrencinin özel Google Drive alanındaki dosyalar:

- Hazırlanmış veri arşivi: `MyDrive/Turk_Plaka_Tanima/hazir_yolo_veri.zip`
- Asıl model: `MyDrive/Turk_Plaka_Tanima/asil_egitim_30epoch/weights/best.pt`
- Son eğitim kontrol noktası: `MyDrive/Turk_Plaka_Tanima/asil_egitim_30epoch/weights/last.pt`
- OCR referansları: `MyDrive/Turk_Plaka_Tanima/Adim6_Ozel_Referans.csv`

`asil_egitim_30epoch` klasör adı planlanan eğitimi ifade eder; tamamlanan eğitim 16 epoch'tur.

1. [Ölçüm defterini](Plaka_Adim6_Olcum.ipynb) Google Colab'da açın.
2. Kendi Drive hesabınızı bağlayın. Yukarıdaki veri arşivi, model ve özel OCR referans dosyalarının erişilebilir olduğunu kontrol edin. Başka bir hesap kullanıyorsanız bu dosyalara yetkili erişim gerekir ve dosya yollarını kendi ortamınıza göre düzenlemelisiniz.
3. Defterdeki kurulum ve veri hazırlama hücrelerini çalıştırın. Asıl modelin `best.pt` ağırlığını kullanarak `split="test"`, `imgsz=640`, `batch=4`, `device="cpu"` ile tespit ölçümünü yapın.
4. Aynı 20 referans kırpımıyla OCR değerlendirmesini gerçekleştirin; sonuçları örnek bazlı CSV ve genel ölçüm tablosuyla karşılaştırın.

Bu talimatlar önceki gerçek deneylerin koşullarını belgelemektedir. Depodaki düzenlenmiş defterin yeni bir oturumda baştan sona yeniden çalışması henüz doğrulanmamıştır. Model, veri arşivi ve kişisel plaka referansları kamuya açık depoda yer almadığından bağımsız yeniden üretim için gerekli erişim ayrıca sağlanmalıdır. Veri kullanım izni doğrulanmadan gerçek plaka fotoğrafları veya metinleri paylaşılmamalıdır.
