import cv2
import numpy as np
import pytesseract
import imutils

# Görüntüyü yükle ve yeniden boyutlandır
image = cv2.imread('D:\\OpenCV\\test_images\\licence_plate.jpg')
image = imutils.resize(image, width=600)

# Griye çevir ve kenarları bul
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.bilateralFilter(gray, 11, 17, 17)
edged = cv2.Canny(blurred, 30, 200)

# Konturları bul ve en büyük 10 tanesini sırala
cnts = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
cnts = imutils.grab_contours(cnts)
cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:10]

# Plakayı temsil eden dörtgen konturu bul
plate_cnt = None
for c in cnts:
    peri = cv2.arcLength(c, True)
    approx = cv2.approxPolyDP(c, 0.018 * peri, True)
    if len(approx) == 4:
        plate_cnt = approx
        break

# Eğer plaka bulunduysa kırp ve OCR uygula
if plate_cnt is not None:
    mask = np.zeros(gray.shape, np.uint8)
    cv2.drawContours(mask, [plate_cnt], 0, 255, -1)
    new_image = cv2.bitwise_and(image, image, mask=mask)

    (x, y) = np.where(mask == 255)
    (topx, topy) = (np.min(x), np.min(y))
    (bottomx, bottomy) = (np.max(x), np.max(y))
    cropped = gray[topx:bottomx+1, topy:bottomy+1]

    text = pytesseract.image_to_string(cropped, config='--psm 8')
    print("Plaka:", text.strip())

    cv2.imshow("Plaka", cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Plaka bulunamadı.")
