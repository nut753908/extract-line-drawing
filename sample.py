import pyautogui

import cv2
import numpy as np

import mss

with mss.mss() as sct:
  while True:
    img = np.array(sct.grab(sct.monitors[1]))
    (x, y) = pyautogui.position()
    cv2.circle(img, (x, y), 5, (0, 0, 0), 1)
    cv2.imshow("sample", img)
    if cv2.waitKey(25) & 0xFF == ord("q"):
      cv2.destroyAllWindows()
      break
