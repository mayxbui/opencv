import cv2
import random

img = cv2.imread('assets/marcus.png', 1)

print(type(img)) # <class 'numpy.ndarray'>
print(img.shape) # (250, 250, 3) = return (height/row, width/col, channels/pixel)
# in opencv , it's BGR (blue, green, red)
print(img[124][125]) #[ 39  72 143]

for i in range(125):
    for j in range(img.shape[1]):
        img[i][j] = [random.randint(0,255), random.randint(0,255), random.randint(0,255)]

# copy a part of img and paste to somewhere else
tag = img[25:45, 130:150]
img[100:120, 100:120] = tag

if img is None:
    print("NONE")
else:
    cv2.imshow('Image', img) # imShow(alt,src)
    cv2.waitKey(0) # in seconds. 0: wait inifinite until key pressed. (1,2,...) wait that amount of seconds, if not, skip
    cv2.destroyAllWindows()