# Adım 5: YOLOv8 + TrOCR, tek hücrede uçtan uca prototip
# Google Colab; Adım 4'teki kütüphaneler ve eğitilmiş best.pt gereklidir.
from pathlib import Path
import zipfile
import re
import json
import cv2
import numpy as np
import torch
from PIL import Image, ImageOps
from google.colab import drive
from ultralytics import YOLO
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

# 1. Drive bağlantısı ve doğrulama görüntüsünün alınması
drive.mount('/content/drive')
ROOT = Path('/content/drive/MyDrive/Turk_Plaka_Tanima')
WEIGHTS = ROOT / 'cpu_deneme/weights/best.pt'
assert WEIGHTS.is_file(), 'Egitilmis best.pt bulunamadi.'
ORNEK = 'val_000002.jpg'
# Yeni oturumda yalnız gerekli görüntüyü yedekten al; tüm veriyi açma.
fotograf = Path('/content') / ORNEK
with zipfile.ZipFile(ROOT / 'hazir_yolo_veri.zip') as z:
    fotograf.write_bytes(z.read('images/val/' + ORNEK))
with Image.open(fotograf) as im:
    goruntu = cv2.cvtColor(np.array(ImageOps.exif_transpose(im).convert('RGB')), cv2.COLOR_RGB2BGR)

# 2. Eğitilmiş YOLOv8n ile plaka tespiti
model = YOLO(str(WEIGHTS))
sonuc = model.predict(goruntu, conf=0.25, imgsz=320, device='cpu', verbose=False)[0]

# 3. TrOCR modelini hazırla; mevcut Colab modelini varsa tekrar kullan.
device = 'cuda' if torch.cuda.is_available() else 'cpu'
if 'trocr_processor' not in globals() or 'trocr_model' not in globals():
    trocr_processor = TrOCRProcessor.from_pretrained('microsoft/trocr-base-printed')
    trocr_model = VisionEncoderDecoderModel.from_pretrained('microsoft/trocr-base-printed')
trocr_model = trocr_model.to(device).eval()

# 4. Plakayı kırp, mavi şeridi ayır ve görüntüyü iyileştir.
def iyilestir(plaka):
    w = plaka.shape[1]
    hsv = cv2.cvtColor(plaka, cv2.COLOR_BGR2HSV)
    maske = cv2.inRange(hsv, np.array([90, 70, 40]), np.array([140, 255, 255]))
    sol = maske[:, :max(1, int(w * 0.15))]
    sutunlar = np.where((sol > 0).mean(axis=0) > 0.25)[0]
    if len(sutunlar) and int(sutunlar.max()) + 1 < w:
        plaka = plaka[:, int(sutunlar.max()) + 1:]
    gri = cv2.cvtColor(plaka, cv2.COLOR_BGR2GRAY)
    gri = cv2.resize(gri, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    gri = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(gri)
    return Image.fromarray(gri).convert('RGB')

# 5. TrOCR ile oku ve gerçek çıktıları özel Drive'a kaydet.
OUT = ROOT / 'adim5'
OUT.mkdir(parents=True, exist_ok=True)
H, W = goruntu.shape[:2]
kayitlar = []
for i, kutu in enumerate(sonuc.boxes):
    x1, y1, x2, y2 = map(int, kutu.xyxy[0].tolist())
    plaka = goruntu[max(0,y1):min(H,y2), max(0,x1):min(W,x2)]
    if plaka.size == 0:
        continue
    pil = iyilestir(plaka)
    piksel = trocr_processor(images=pil, return_tensors='pt').pixel_values.to(device)
    with torch.inference_mode():
        ids = trocr_model.generate(piksel, max_length=20, num_beams=5)
    ham = trocr_processor.batch_decode(ids, skip_special_tokens=True)[0]
    metin = re.sub(r'[^A-Z0-9]', '', ham.upper())
    guven = float(kutu.conf[0])
    pil.save(OUT / f'ozel_plaka_{i}.png')
    kayitlar.append({'ham_metin': ham, 'plaka': metin, 'tespit_guveni': guven})
    print('OKUNAN PLAKA (ozel):', metin)

(OUT / 'ozel_sonuc.json').write_text(json.dumps(kayitlar, ensure_ascii=False, indent=2), encoding='utf-8')

# 6. Kamuya açık depo için plaka metni içermeyen gerçek sayısal çıktı
satirlar = ['ADIM 5 - UCTAN UCA DENEME', f'Girdi: {ORNEK} (dogrulama)',
            f'Tespit sayisi: {len(sonuc.boxes)}',
            f'Bos olmayan OCR cikti sayisi: {sum(bool(k["plaka"]) for k in kayitlar)}']
for i, k in enumerate(kayitlar, 1):
    satirlar.append(f'Plaka {i}: tespit guveni = {100*k["tespit_guveni"]:.2f}%, OCR karakter sayisi = {len(k["plaka"])}')
satirlar.append('Tam eslesme ve CER: referans ile ayrica kontrol edilmelidir.')
satirlar.append('ISLEM TAMAMLANDI!')
rapor = '\n'.join(satirlar)
(OUT / 'Adim5_Sonuc.txt').write_text(rapor, encoding='utf-8')
print('\n' + rapor)
print('Kayit klasoru:', OUT)
