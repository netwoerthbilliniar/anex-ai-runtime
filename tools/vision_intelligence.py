import pyautogui
import pytesseract

from PIL import Image

from core.logger import logger
from core.context_bus import context_bus


# ============================================
# TESSERACT PATH
# ============================================

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# ============================================
# CAPTURE SCREEN
# ============================================

def capture_screen():

    logger.info(
        "[VISION] Capturing Screen"
    )

    file_name = "vision_screen.png"

    screenshot = pyautogui.screenshot()

    screenshot.save(file_name)

    return file_name


# ============================================
# READ SCREEN TEXT
# ============================================

def read_screen_text():

    try:

        file_name = capture_screen()

        logger.info(
            "[VISION] Running OCR"
        )

        image = Image.open(file_name)

        text = pytesseract.image_to_string(
            image
        )

        text = text.strip()

        context_bus.set(
            "last_screen_text",
            text
        )

        logger.info(
            "[VISION] OCR Completed"
        )

        return text

    except Exception as e:

        logger.error(
            f"[VISION ERROR] {e}"
        )

        return None