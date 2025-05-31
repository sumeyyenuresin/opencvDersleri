import numpy
import matplotlib
import cv2

img = cv2.imread("C:\\Users\\sümeyyenur esin\\Desktop\\klon.jpg",0)
cv2.namedWindow("image",cv2.WINDOW_NORMAL)

cv2.imshow("image",img)
cv2.imwrite("klon.jpg",img)
cv2.waitKey(0)
cv2.destroyAllWindows()