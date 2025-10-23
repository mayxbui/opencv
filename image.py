import cv2

img = cv2.imread('assets/marcus.png', 1)

img = cv2.resize(img, (0,0), fx=2, fy=2)
img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

cv2.imwrite('new-img.png', img)

if img is None:
    print("NONE")
else:
    cv2.imshow('Image', img) # imShow(alt,src)
    cv2.waitKey(0) # in seconds. 0: wait inifinite until key pressed. (1,2,...) wait that amount of seconds, if not, skip
    cv2.destroyAllWindows()