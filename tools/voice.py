import pyttsx3
import threading

def speak(text):
    def run():
        try:
            engine = pyttsx3.init()   # ✅ new engine every time

            voices = engine.getProperty('voices')
            engine.setProperty('voice', voices[0].id)

            engine.setProperty('rate', 170)

            engine.say(text)
            engine.runAndWait()
            engine.stop()   # ✅ important

        except Exception as e:
            print("Voice error:", e)

    threading.Thread(target=run, daemon=True).start()