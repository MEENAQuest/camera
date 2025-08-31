#cv2 is the module name used to import and interact with OpenCV (Open Source Computer Vision Library) in Python. 
#OpenCV is a comprehensive library for computer vision and machine learning tasks.
import cv2
#Creates a video-capture object for camera index 0 (usually your built-in webcam). 
#If you had multiple cameras, you could try 1, 2, etc.
cap = cv2.VideoCapture(0)

while True:
    #The .read() method returns two values, which are then unpacked into the success and image variables.
    #success: True if a frame was read, else False (camera busy/unavailable).
    #image: the actual frame as a NumPy array (BGR color by default in OpenCV).
    success, image = cap.read()
    #Flips the frame horizontally (flipCode=1) to create a mirror effect (more natural for webcam previews). 
    #Other options: 0 (vertical), -1 (both axes).
    image = cv2.flip(image, 1)
    #Opens (once) and continually updates a window with the latest frame.
    cv2.imshow("Output", image)
    #processes window events and waits ~1 ms for a key. It returns the integer code of the key pressed, or -1 if none.
    # Quit the window on pressing Spacebar key
    key = cv2.waitKey(1)
    if key == 32:
        break
#ensuring a clean and proper shutdown of the video stream or camera connection
cap.release()
#Destroys any OpenCV-created GUI windows.
cv2.destroyAllWindows()
