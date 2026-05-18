import os
import time
import logging

import cv2
import numpy as np
import pytesseract
from PIL import ImageGrab


# ============================================
# LOGGING
# ============================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# ============================================
# TESSERACT SETUP
# ============================================

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

os.environ["TESSDATA_PREFIX"] = (
    r"C:\Program Files\Tesseract-OCR\tessdata"
)


# ============================================
# CAPTURE SCREEN
# ============================================

def capture_screen():

    try:

        logging.info("[VISION] Capturing Screen")

        screenshot = ImageGrab.grab()

        frame = np.array(screenshot)

        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_RGB2BGR
        )

        return frame

    except Exception as e:

        logging.error(f"[VISION ERROR] {e}")

        return None


# ============================================
# OCR READ
# ============================================

def read_screen_text():

    try:

        frame = capture_screen()

        if frame is None:

            return None

        logging.info("[VISION] Running OCR")

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        gray = cv2.threshold(
            gray,
            150,
            255,
            cv2.THRESH_BINARY
        )[1]

        text = pytesseract.image_to_string(
            gray,
            lang="eng"
        )

        text = text.strip()

        if text == "":

            return None

        return text

    except Exception as e:

        logging.error(f"[VISION ERROR] {e}")

        return None


# ============================================
# SAVE SCREENSHOT
# ============================================

def save_screenshot(filename="vision_capture.png"):

    try:

        frame = capture_screen()

        if frame is None:

            return False

        cv2.imwrite(filename, frame)

        logging.info(
            f"[VISION] Screenshot Saved: {filename}"
        )

        return True

    except Exception as e:

        logging.error(f"[VISION ERROR] {e}")

        return False


# ============================================
# LIVE OCR LOOP
# ============================================

def live_screen_reader(delay=5):

    logging.info("[VISION] Live Screen Reader Started")

    while True:

        text = read_screen_text()

        print("\n==============================")
        print("SCREEN TEXT")
        print("==============================\n")

        print(text)

        time.sleep(delay)


# ============================================
# TEST
# ============================================

if __name__ == "__main__":

    print("\nREADING SCREEN...\n")

    text = read_screen_text()

    print("\nSCREEN TEXT:\n")

    print(text)