import pyttsx3
import threading

from core.logger import logger


def speak(text):

    def run():

        try:

            logger.info(
                f"Speaking: {text}"
            )

            engine = pyttsx3.init()

            voices = engine.getProperty(
                "voices"
            )

            engine.setProperty(
                "voice",
                voices[0].id
            )

            engine.setProperty(
                "rate",
                170
            )

            engine.say(text)

            engine.runAndWait()

            engine.stop()

        except Exception as e:

            logger.error(
                f"Voice Output Error: {e}"
            )

    threading.Thread(
        target=run,
        daemon=True
    ).start()