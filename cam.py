import cv2
import mediapipe as mp

cap = cv2.VideoCapture(0)

while True:
    success, image = cap.read()

    image = cv2.flip(image, 1)
    cv2.imshow("Media Controller", image)

    # Quit the window on pressing Sapcebar key
    key = cv2.waitKey(1)
    if key == 32:
        break

cv2.destroyAllWindows()
