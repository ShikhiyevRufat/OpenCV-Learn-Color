import cv2
import numpy as np
from color_dataset import dataset

cap = cv2.VideoCapture(0)
roi_selected = False

df = dataset()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    cv2.imshow("Video", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        roi = cv2.selectROI("Video", frame, showCrosshair=True, fromCenter=False)
        x, y, w, h = roi
        roi_selected = True
        roi_image = frame[y:y+h, x:x+w].copy() 
        print("Img colors:", roi_image)
        cv2.imshow("Selected ROI", roi_image)

        average_color = roi_image.mean(axis=(0,1)).astype(int)
        print("Average:", average_color)

    if key == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
