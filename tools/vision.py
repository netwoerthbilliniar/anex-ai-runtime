import pyautogui
import pytesseract

# ============================================
# TESSERACT PATH
# ============================================

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# ============================================
# SCREENSHOT FUNCTION
# ============================================

def take_screenshot():

    file = "screenshot.png"

    img = pyautogui.screenshot()

    img.save(file)

    return file


# ============================================
# OCR SCREEN READER
# ============================================

def read_screen_text():

    try:

        print("\n[VISION] Capturing Screen...")

        screenshot = pyautogui.screenshot()

        print("[VISION] Running OCR...")

        text = pytesseract.image_to_string(
            screenshot
        )

        text = text.strip()

        if not text:

            return "No readable text found."

        return text

    except Exception as e:

        print("[VISION ERROR]", e)

        return None