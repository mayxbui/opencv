import numpy as np
import cv2

capture = cv2.VideoCapture(0)
    # number of webcam (0: 1 cam, 1: 2 cams,...)
    # or a video file ('filename')

while True:
    ret, frame = capture.read()
        # .read() return the image itself (numPy array), frame
    
    width=int(capture.get(3))
    height=int(capture.get(4))
    
    image = np.zeros(frame.shape, np.uint8)
    smaller_frame = cv2.resize(frame,(0,0), fx=0.5, fy=0.5)
    image[:height//2, :width//2] = smaller_frame
    image[height//2:, :width//2] = cv2.rotate(smaller_frame, cv2.ROTATE_180)
    image[:height//2, width//2:] = smaller_frame
    image[height//2:, width//2:] = cv2.rotate(smaller_frame, cv2.ROTATE_180)

    cv2.imshow('frame', image) # title, var
    
    
    
    if cv2.waitKey(1) == ord('q'): # waitKey(1 milisecond)
        break

capture.release()
cv2.destroyAllWindows()
