import cv2
import time

def capture_camera():

    cam = cv2.VideoCapture(0)

    ret, frame = cam.read()

    if ret:

        filename = f"outputs/cam_{int(time.time())}.png"

        cv2.imwrite(filename, frame)

        cam.release()

        return filename

    cam.release()

    return "Camera failed"