# =========================
# IMPORT FIX
# =========================

import sys
import os

sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

# =========================
# IMPORTS
# =========================

import time

from tools.wake_word import detect_wake_word
from tools.voice_input import listen_whisper
from tools.voice import speak

from core.agent import run_agent


# =========================
# CONFIG
# =========================

WAKE_WORDS = ["anex", "nx", "alex"]

print("=" * 50)
print("ANEX Voice Runtime Started")
print("=" * 50)

print("[SYSTEM] Passive listening active...")
print()


# =========================
# MAIN LOOP
# =========================

while True:

    try:

        # -------------------------
        # PASSIVE WAKE LISTENING
        # -------------------------

        print("[WAKE] Listening for wake word...")

        wake_detected = detect_wake_word(WAKE_WORDS)

        if wake_detected:

            print()
            print("[WAKE] Wake word detected!")
            speak("Yes Nikhil, I am listening.")

            # -------------------------
            # WHISPER COMMAND MODE
            # -------------------------

            print("[VOICE] Switching to Whisper mode...")
            print("[VOICE] Speak your command...")

            command = listen_whisper()

            # Empty protection
            if not command:
                print("[VOICE] No command detected.")
                speak("I did not hear anything.")
                continue

            print()
            print(f"[USER] {command}")

            # -------------------------
            # AGENT PROCESSING
            # -------------------------

            print("[AGENT] Thinking...")

            response = run_agent(command)

            # Empty response protection
            if not response:
                response = "I could not generate a response."

            print()
            print(f"[ANEX] {response}")

            # -------------------------
            # SPEAK RESPONSE
            # -------------------------

            speak(response)

            print()
            print("[SYSTEM] Returning to passive listening...")
            print()

            time.sleep(1)

    except KeyboardInterrupt:

        print("\n[SYSTEM] Voice runtime stopped.")
        break

    except Exception as e:

        print()
        print("[ERROR]")
        print(e)
        print()

        try:
            speak("An error occurred.")
        except:
            pass

        time.sleep(2)