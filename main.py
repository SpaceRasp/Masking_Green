import cv2
import numpy as np
import time

print("OpenCV version:", cv2.__version__)

video_path = "C:/Users/avane/Documents/Image/video_2/download.mp4"
capture_video = cv2.VideoCapture(video_path)

if not capture_video.isOpened():
    print("ERROR : CANNOT OPEN THIS FILE")
    exit()

background = None
print("Capturing background from video...")

# Read first 60 frames to get a clean background
for i in range(60):
    ret, frame = capture_video.read()
    if ret:
        background = frame

if background is None:
    print("ERROR: Failed to capture background")
    exit()

# Flip background if needed (optional)
background = np.flip(background, axis=1)

print("Background captured successfully!")

capture_video.set(cv2.CAP_PROP_POS_FRAMES, 0)

while True:
    ret, img = capture_video.read()
    if not ret:
        break

    img = np.flip(img, axis=1)

    # Convert BGR to HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    lower_green1 = np.array([40, 70, 70])
    upper_green1 = np.array([80, 255, 255])


    mask1 = cv2.inRange(hsv, lower_green1, upper_green1)

    mask = mask1

    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)

    mask_inv = cv2.bitwise_not(mask)

    res1 = cv2.bitwise_and(background, background, mask=mask)
    res2 = cv2.bitwise_and(img, img, mask=mask_inv)

    final_output = cv2.addWeighted(res1, 1, res2, 1, 0)

    cv2.imshow("INVISIBLE MAN - VIDEO", final_output)

    if cv2.waitKey(25) == 27:  # ESC key
        break

capture_video.release()
cv2.destroyAllWindows()