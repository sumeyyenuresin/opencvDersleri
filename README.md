# OpenCV Dersleri 👁️

Python ve **OpenCV** ile görüntü işleme ve bilgisayarlı görü üzerine 20 bölümlük çalışma notlarım.
Temel resim/video işlemlerinden başlayıp yüz, göz, araç ve plaka algılama gibi uygulamalara kadar ilerliyor.

*Image processing and computer vision exercises with Python & OpenCV — from the basics to face, vehicle and license plate detection.*

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)
[![syntax check](https://github.com/sumeyyenuresin/opencvDersleri/actions/workflows/syntax.yml/badge.svg)](https://github.com/sumeyyenuresin/opencvDersleri/actions/workflows/syntax.yml)

## 📚 İçerik

| # | Konu | Neler var? |
|---|---|---|
| 1 | [Giriş](1.giris) | Resim okuma, video okuma/kaydetme, telefon kamerası bağlama, en-boy oranı |
| 2 | [Çizim](2.cizim) | Çizim fonksiyonları, yazı yazdırma, trackbar uygulaması |
| 3 | [Temel işlemler](3.temel%20islemler) | Renk uzayları, eşikleme, bulanıklaştırma, morfolojik işlemler, Canny, köşe tespiti, histogram |
| 4 | [Contours](4.contours) | Kontur bulma, alan hesabı, convex hull, convexity defects |
| 5 | [Hough Transform](5.hough%20transform) | Doğru ve çember tespiti |
| 6 | [Alıştırmalar 1](6.alistirmalar1) | Arka plan çıkarma, HSV ile renkli nesne tespiti, şekil tespiti, göz takibi, fare olayları |
| 7 | [Alıştırmalar 2](7.alistirmalar2) | Şablon eşleme, görüntü karşılaştırma, bulanık görüntü tespiti |
| 8 | [Haar Cascade](8.haar%20cascade) | Haar cascade sınıflandırıcı dosyası |
| 9 | [Yüz algılama](9.yuz%20algilama) | Resim, video ve webcam üzerinde yüz tespiti |
| 10 | [Göz algılama](10.goz%20algilama) | Resim, video ve webcam üzerinde göz tespiti |
| 11 | [İnsan bedeni algılama](11.insan%20bedeni%20algilama) | Resim ve videoda vücut tespiti |
| 12 | [Trafikte araç algılama](12.trafikte%20arac%20algilama) | Araç tespiti ve nesne izi sürme |
| 13 | [Gülümseme algılama](13.%20gulumseme%20algilama) | Resim, video ve webcam üzerinde gülümseme tespiti |
| 14 | [Kendi cascade dosyanı oluştur](14.kendi%20cascade%20dosyani%20olustur) | Kendi eğittiğim araç cascade'i (`car_cascade.xml`) |
| 15 | [Resimdeki metni okuma](15.resimdeki%20metni%20okuma) | Tesseract OCR ile Türkçe metin okuma |
| 16 | [Araç plakası okuma](16.arac%20plakasi%20okuma) | Resimden plaka bulma ve okuma |
| 17 | [Trafikte araç sayma](17.trafikte%20arac%20sayma) | Arka plan çıkarma (MOG2) ile çizgiden geçen araçları sayma |
| 18 | [El hareketini algılama](18.el%20hareketini%20algilama) | Webcam'de el hareketi ve parmak sayısı tespiti |
| 19 | [Ekrana resim çizme](19.ekrana%20resim%20cizme) | Webcam'de mavi bir nesneyi takip ederek havada renkli çizim yapma |
| 20 | [NumPy ve Matplotlib](20.numpy%20ve%20matplotlib) | Dizi işlemleri, görüntü kanalları, BGR/RGB/gri dönüşümleri, görselleştirme |

## 🚀 Kurulum

```bash
git clone https://github.com/sumeyyenuresin/opencvDersleri.git
cd opencvDersleri
pip install -r requirements.txt
```

Bir örneği çalıştırmak için ilgili klasöre girip dosyayı çalıştırman yeterli:

```bash
cd "9.yuz algilama"
python face_detection_webcam.py
```

> **Not:** Bazı dosyalarda resim/video yolları kendi bilgisayarıma göre yazılı (ör. `D:\OpenCV\...`).
> Çalıştırmadan önce bu yolları kendi dosyalarınla değiştir.

### OCR bölümleri (15 ve 16) için

`pytesseract`, [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) programının bilgisayarda kurulu olmasını ister.
Türkçe metin için `tur` dil paketini de kurman gerekir.

## 🛠 Kullanılan teknolojiler

- Python 3
- OpenCV (`opencv-python`)
- NumPy, Matplotlib
- Tesseract OCR (`pytesseract`, Pillow)
- imutils

---

⭐ Faydalı bulduysan repoya yıldız bırakabilirsin!
