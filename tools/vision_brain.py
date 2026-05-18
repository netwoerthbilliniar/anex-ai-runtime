import time
import logging

from tools.vision_intelligence import (
    read_screen_text
)


# ============================================
# LOGGING
# ============================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# ============================================
# APP DETECTION
# ============================================

def detect_active_app(text):

    text = text.lower()

    if "visual studio code" in text or "vs code" in text:
        return "VS Code"

    if "chrome" in text:
        return "Google Chrome"

    if "youtube" in text:
        return "YouTube"

    if "chatgpt" in text:
        return "ChatGPT"

    if "cmd.exe" in text or "system32" in text:
        return "Command Prompt"

    if "explorer" in text:
        return "File Explorer"

    return "Unknown"


# ============================================
# ACTIVITY DETECTION
# ============================================

def detect_activity(text):

    text = text.lower()

    if "python" in text:
        return "Python Development"

    if "git" in text:
        return "Git Operations"

    if "youtube" in text:
        return "Watching Videos"

    if "chatgpt" in text:
        return "AI Interaction"

    if "arduino" in text:
        return "Arduino Development"

    if "error" in text:
        return "Debugging"

    return "General Usage"


# ============================================
# RISK DETECTION
# ============================================

def detect_risk(text):

    text = text.lower()

    dangerous_keywords = [
        "delete",
        "format",
        "shutdown",
        "rm -rf",
        "del /f",
        "taskkill",
        "reg delete"
    ]

    for keyword in dangerous_keywords:

        if keyword in text:

            return "high"

    return "low"


# ============================================
# TASK INFERENCE
# ============================================

def infer_possible_task(text):

    text = text.lower()

    if "test_vision" in text:
        return "Testing Vision Module"

    if "runtime" in text:
        return "Managing Runtime System"

    if "scheduler" in text:
        return "Testing Scheduler"

    if "yolo" in text:
        return "Running Object Detection"

    if "whisper" in text:
        return "Voice AI Processing"

    return "Unknown Task"


# ============================================
# BUILD INTELLIGENCE REPORT
# ============================================

def analyze_screen():

    logging.info("[VISION BRAIN] Reading Screen")

    text = read_screen_text()

    if not text:

        logging.warning("[VISION BRAIN] No Text Found")

        return None

    report = {

        "timestamp": time.time(),

        "active_app": detect_active_app(text),

        "activity": detect_activity(text),

        "possible_task": infer_possible_task(text),

        "risk_level": detect_risk(text),

        "raw_text": text[:1000]
    }

    logging.info("[VISION BRAIN] Analysis Complete")

    return report


# ============================================
# LIVE ANALYSIS LOOP
# ============================================

def live_vision_brain(delay=5):

    print("\n===================================")
    print("      ANEX VISION BRAIN")
    print("===================================\n")

    while True:

        report = analyze_screen()

        print("\n===================================")
        print("VISION REPORT")
        print("===================================\n")

        print(report)

        time.sleep(delay)


# ============================================
# TEST
# ============================================

if __name__ == "__main__":

    report = analyze_screen()

    print("\n===================================")
    print("VISION REPORT")
    print("===================================\n")

    print(report)