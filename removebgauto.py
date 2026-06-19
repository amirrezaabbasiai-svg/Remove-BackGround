import cv2
import numpy as np

img = cv2.imread("e.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
largest_contour = max(contours, key=cv2.contourArea)
x, y, w, h = cv2.boundingRect(largest_contour)
rect = (x, y, w, h)

mask = np.zeros(img.shape[:2], np.uint8)
bgmodel = np.zeros((1, 65), np.float64)
fgmodel = np.zeros((1, 65), np.float64)
cv2.grabCut(img,mask,rect,bgmodel,fgmodel,5,cv2.GC_INIT_WITH_RECT)
mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
result = img * mask2[:, :, np.newaxis]

cv2.imwrite("output.jpg", result)
cv2.imshow("Result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()