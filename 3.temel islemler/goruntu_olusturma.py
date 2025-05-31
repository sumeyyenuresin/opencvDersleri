import cv2
import numpy as np

#img = np.zeros((10,10,3), np.uint8)
img = np.zeros((10,10), np.uint8)

img[0,0] = 255
img[0,0] = 200
img[0,0] = 100
img[0,0] = 15

"""
img[0,0] = (255,2555,255)
img[0,0] = (255,2555,200)
img[0,0] = (255,2555,150)
img[0,0] = (255,2555,15)
"""
img = cv2.resize(img, (1000, 1000), interpolation=cv2.INTER_AREA)

cv2.imshow("Canvas", img)
cv2.waitKey(0)
cv2.destroyAllWindows()