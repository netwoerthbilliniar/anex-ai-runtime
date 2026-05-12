import pyautogui
import time

def capture_screen():

    filename = f"outputs/screen_{int(time.time())}.png"

    screenshot = pyautogui.screenshot()

    screenshot.save(filename)

    return filename