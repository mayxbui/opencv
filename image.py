import numpy as np
import cv2

capture = cv2.VideoCapture(0)
    # number of webcam (0: 1 cam, 1: 2 cams,...)
    # or a video file ('filename')

while True:
    ret, frame = capture.read()
    width=int(capture.get(3))
    height=int(capture.get(4))
    
    img = cv2.line(frame, (0,0), (width,height), (196,184,238), 5)
        # line(source img, start pos, end pos, color, line thickness)

    img = cv2.line(img,(0,height),(width, 0), (196,184,238),5)
    img = cv2.rectangle(img,(100,100),(200,200), (61,226,255),-1)
        # rectangle/circle(src, center pos, rad, color, thickness)
        # thickness = -1 meaning filled rec
    img = cv2.circle(img, (300,300), 60, (50,50,255), 8)
    font = cv2.FONT_HERSHEY_COMPLEX_SMALL
    img = cv2.putText(img, 'May is great!',(20,height-10),font,1.5,(0,0,0),5,cv2.LINE_AA )


    cv2.imshow('frame', frame) # title, var
    
    if cv2.waitKey(1) == ord('q'): # waitKey(1 milisecond)
        break

capture.release()
cv2.destroyAllWindows()
