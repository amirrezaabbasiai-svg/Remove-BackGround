import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("e.jpg")
mask = np.zeros(img.shape[:2],np.uint8)
bgmodel = np.zeros((1,65),np.float64)
fgmodel = np.zeros((1,65),np.float64)
rect = (221,317,427,954)
cv2.grabCut(img,mask,rect,bgmodel,fgmodel,5,cv2.GC_INIT_WITH_RECT)
mask2 = np.where((mask==2)|(mask==0),0,1).astype('uint8')
result = img*mask2[ : , : ,np.newaxis]

cv2.imwrite("output.jpg", result)
cv2.imshow("Result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()