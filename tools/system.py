import os

def open_app(app_name):
    if "chrome" in app_name:
        os.system("start chrome")
        return "Chrome opened"

    if "notepad" in app_name:
        os.system("start notepad")
        return "Notepad opened"

    return "App not recognized"