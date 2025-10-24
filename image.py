import numpy as np
import cv2

capture = cv2.VideoCapture(0)
    # number of webcam (0: 1 cam, 1: 2 cams,...)
    # or a video file ('filename')

while True:
    ret, frame = capture.read()
    width=int(capture.get(3))
    height=int(capture.get(4))
    
    # HSV = hue, saturation, lightness/brightness
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) # conver BGR to HSV
    lower_blue = np.array([90,50,50])
    upper_blue = np.array([130,255,255])

    mask = cv2.inRange(hsv,lower_blue,upper_blue) # only show color in range of lower and upper bound
        # mask return 0 and 1. if it's the color, show 1, if not, show 0
    result = cv2.bitwise_and(frame, frame,mask=mask) # computer system for bitwise and

    cv2.imshow('frame', result) # title, var
    
    if cv2.waitKey(1) == ord('q'): # waitKey(1 milisecond)
        break

capture.release()
cv2.destroyAllWindows()
