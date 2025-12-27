# references:
# - https://python-mss.readthedocs.io/examples.html
# - https://opencv.org/blog/edge-detection-using-opencv/


import pyautogui

import cv2
import numpy as np

import mss


def sobel_operator(gray):
  sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=1)
  sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=1)
  gradient_magnitude = cv2.magnitude(sobelx, sobely)
  gradient_magnitude = cv2.convertScaleAbs(gradient_magnitude)
  return gradient_magnitude

def laplacian_operator(gray):
  laplacian = cv2.Laplacian(gray, cv2.CV_64F)
  laplacian_abs = cv2.convertScaleAbs(laplacian)
  return laplacian_abs

def canny_edge_detection(gray):
  blur = cv2.GaussianBlur(gray, (5, 5), 1.4)
  edges = cv2.Canny(blur, threshold1=100, threshold2=200)
  return edges


with mss.mss() as sct:
  while True:
    # capture screen
    img = np.array(sct.grab(sct.monitors[1]))

    # add cursor circle
    (x, y) = pyautogui.position()
    cv2.circle(img, (x, y), 5, (0, 0, 0), 1)

    # detect edge
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    result = sobel_operator(gray)
    inverted = cv2.bitwise_not(result)

    # show
    cv2.imshow("sample", inverted)
    if cv2.waitKey(25) & 0xFF == ord("q"):
      cv2.destroyAllWindows()
      break
