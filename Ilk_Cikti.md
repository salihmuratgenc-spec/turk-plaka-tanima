# Adım 4 – İlk gerçek çalışma çıktısı (7 Aralık 2026)

Kaynak: öğrencinin `Plaka_YOLOv8_Yeniden_Egitim (1).ipynb` defterindeki kayıtlı hücre çıktıları. Aşağıdaki sayılar bu çalıştırmadan aktarılmıştır. Görüntüler ve tam plaka metinleri paylaşım izni doğrulanmadığı için çıkarılmıştır. Bu belge ham logun tamamı değildir.

## Veri hazırlama

| Ölçüm | Değer |
|---|---:|
| Bulunan görüntü | 1955 |
| Birebir tekrar | 9 |
| Geçersiz görüntü veya etiket | 6 |
| Kabul edilen | 1940 |
| Eğitim | 1358 |
| Doğrulama | 291 |
| Test | 291 |
| EXIF düzeltme (train / val / test) | 269 / 55 / 62 |
| Kalan EXIF yön etiketi (train / val / test) | 0 / 0 / 0 |
| Hazır ZIP boyutu (MiB) | 2973.65 |

## CPU deneme eğitimi

YOLOv8n, 3 epoch, 320 piksel, batch 4, fraction 0.15, seed 42. 291 doğrulama görüntüsü ve 314 plaka kutusu. Eğitim süresi çıktıda 0.081 saat. Eğitim logunda bazı JPEG dosyalarının otomatik onarıldığı bildirildi.

| Epoch | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|
| 1 | 0.00352 | 0.936 | 0.0252 | 0.0116 |
| 2 | 0.783 | 0.707 | 0.778 | 0.471 |
| 3 | 0.941 | 0.858 | 0.924 | 0.603 |
| best.pt son doğrulama | 0.941 | 0.859 | 0.924 | 0.603 |

Kayıt: `Turk_Plaka_Tanima/cpu_deneme/weights/best.pt` (6.2 MB; Drive). `last.pt` de oluşturulmuştur. Bunlar doğrulama sonuçlarıdır.

## İlk tespit ve TrOCR denemesi

- `val_000000.jpg`: conf=0.50 ile 0 tespit; conf=0.25 ile 1 tespit. Düşük güven eşiği deneme amaçlıdır.
- `val_000002.jpg`: conf=0.25, imgsz=320 ile 1 tespit; güven 0.48260438442230225.
- TrOCR: `microsoft/trocr-base-printed`; ilk metin referanstan bir ek karakterle farklıdır. HSV ile mavi şerit ayırma, gri ton, 3x büyütme ve CLAHE sonrasında görsel referansla tam eşleşme sağlandı.
- Tek örnek CER: 1/8 = %12.5 → 0/8 = %0 (boşluklar çıkarılmıştır). Tam eşleşme: hayır → evet.
- TrOCR yükleme çıktısında encoder.pooler.dense.weight ve bias için MISSING uyarısı görülmüş, fakat çıkarım tamamlanmıştır.
- Gerçek plaka görseli ve metinleri öğrencinin Drive hesabında `ilk_plaka_0.png`, `ilk_okuma_0.txt`, `duzeltilmis_plaka.png`, `iyilestirilmis_okuma.txt` olarak kayıtlıdır; kamuya açık kopyaya alınmamıştır.

**Sınırlar:** Bu tek örnek üzerinde geliştirme yapılmıştır. Tüm test kümesinin OCR doğruluğu, CER ve mAP değerleri henüz ölçülmemiştir. Aynı araca ait farklı fotoğraflar için gruplama kontrolü henüz yapılmamıştır.
