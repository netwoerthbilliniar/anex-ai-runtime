import pyautogui

def take_screenshot():
    file = "screenshot.png"
    img = pyautogui.screenshot()
    img.save(file)
    return file