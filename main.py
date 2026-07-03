import cv2
from PIL import Image
from util import get_limits

yellow = (0, 255, 255) #yellow in BGR
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    # convert the frame to HSV color space and create a mask for yellow color
    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_limit, upper_limit = get_limits(color=yellow) 
    mask = cv2.inRange(hsvImage, lower_limit, upper_limit)

    #draw bounding box around the detected yellow object
    mask_ = Image.fromarray(mask) #transform the mask to a PIL image
    bbox = mask_.getbbox() # get the bounding box of the detected yellow object

    if bbox is not None:
        x1, y1, x2, y2 = bbox
        frame = cv2.rectangle(frame, (x1,y1), (x2, y2), (0, 255, 0), 2) #draw a green rectangle around the detected yellow object

    print(bbox) #print the bounding box coordinates
    cv2.imshow('Video Feed', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()