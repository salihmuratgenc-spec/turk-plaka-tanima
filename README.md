# YOLOv8 ve TrOCR ile Türk Plaka Tanıma Sistemi

## Proje tanımı
Bu projenin amacı, araç fotoğraflarındaki Türk plakalarını otomatik olarak tespit eden ve plaka metnini üreten bir yazılım sistemi geliştirmektir. Sistemin ilk aşamasında YOLOv8 modeli kullanılarak araç görüntüsündeki plaka bölgesi tespit edilip kırpılacak, ikinci aşamada TrOCR modeli kullanılarak plaka üzerindeki karakterler okunacaktır. Sistemin girdisi araç fotoğrafı, çıktısı ise plaka metni olacak ve her iki aşamanın başarısı eğitimden bağımsız bir test veri seti üzerinde değerlendirilecektir.

## Blok şema
Görüntü → YOLOv8 tespit → Plaka kırpma → TrOCR okuma → Plaka metni

## Başarı ölçütleri
| Aşama | Ölçüt | Nasıl hesaplanır? | Hedef değer |
|---|---|---|---|
| Tespit | mAP@0.5 | IoU eşiği 0.5 için sınıflar üzerinden ortalama AP hesaplanır. | \_\_\_ |
| Okuma | Tam plaka eşleşme oranı | Tam doğru okunan plaka sayısı / test edilen plaka sayısı × 100 | \_\_\_ |
| Okuma | Karakter hata oranı (CER) | Toplam ekleme, silme ve değiştirme hatası / toplam gerçek karakter sayısı × 100 | \_\_\_ |

## Kapsam dışı durumlar
- Canlı kamera, video ve gerçek zamanlı araç takibi.
- Yabancı ülke plakaları.
- Tamamen kapalı, okunamayacak derecede hasarlı veya aşırı bulanık plakalar.

## Açık sorular
1. Etiketli Türk plakası veri seti hangi kaynaktan temin edilecek?
2. Hazır eğitilmiş modeller mi kullanılacak, yoksa modeller yeniden eğitilecek mi?
3. Eğitim, doğrulama ve bağımsız test veri setleri nasıl oluşturulacak?

## Veri
- Kaynak: \_\_\_
- Görüntü sayısı: \_\_\_
- Etiket biçimi: \_\_\_

## Planlanan klasör yapısı
- `data/`: Görüntüleri ve etiketleri içerir.
- `src/`: Tespit, kırpma, okuma ve değerlendirme kodlarını içerir.
- `notebooks/`: Eğitim ve deney defterlerini içerir.
- `results/`: Test sonuçlarını ve örnek çıktıları içerir.

## Sonraki adım: Benzer çalışmalar
- [ ] YOLO tabanlı plaka tespit çalışmalarını ve kullandıkları veri setlerini incele.
- [ ] TrOCR ve diğer plaka okuma yöntemlerinin eğitim ve değerlendirme yaklaşımlarını incele.
- [ ] Çalışmaların mAP, tam plaka eşleşmesi ve CER ölçütlerini, test koşullarıyla birlikte karşılaştır.
