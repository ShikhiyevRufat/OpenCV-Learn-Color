import cv2
import numpy as np
from color_dataset import dataset

cap = cv2.VideoCapture(0)
roi_selected = False

df = dataset()

def calculate_rgb(average_color_rgb, dataset_rgb):
    r = dataset_rgb[0] - average_color_rgb[0]
    g = dataset_rgb[1] - average_color_rgb[1]
    b = dataset_rgb[2] - average_color_rgb[2]

    result = np.sqrt(r**2 + g**2+ b**2)

    return result

text = 'TEXT ON VIDEO'
text_color = (0, 255, 255)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        roi = cv2.selectROI("Video", frame, showCrosshair=True, fromCenter=False)
        x, y, w, h = roi
        roi_selected = True
        roi_image = frame[y:y+h, x:x+w].copy() 
        cv2.imshow("Selected ROI", roi_image)

        average_color = roi_image.mean(axis=(0,1)).astype(int) 
        average_color_rgb = (average_color[2], average_color[1], average_color[0])

        max_distance = float("inf")

        for i, colors in dataset().iterrows():
            color_name = colors["color_name"]
            colors_rgb = colors["rgb_color"]

            result_distance = calculate_rgb(average_color_rgb, colors_rgb)

            if result_distance < max_distance:
                max_distance = result_distance
                min_color_name = color_name

        if min_color_name:
            print(average_color)
            text = f"Your color is {min_color_name}"
            text_color = (int(average_color[0]), int(average_color[1]), int(average_color[2]))


    cv2.putText(frame, 
        text, 
        (50, 50), 
        cv2.FONT_HERSHEY_SIMPLEX, 1, 
        text_color, 
        2, 
        cv2.LINE_4)
        
    cv2.imshow("Video", frame)

    if key == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()



