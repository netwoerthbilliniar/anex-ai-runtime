import speech_recognition as sr

from core.logger import logger


recognizer = sr.Recognizer()


def detect_wake_word(wake_words):

    try:

        with sr.Microphone() as source:

            logger.info(
                "Listening for wake word..."
            )

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=3
            )

        text = recognizer.recognize_google(
            audio
        ).lower()

        logger.info(
            f"Wake Audio: {text}"
        )

        for word in wake_words:

            if word.lower() in text:

                logger.info(
                    f"Wake Word Detected: {word}"
                )

                return True

        return False

    except Exception as e:

        logger.error(
            f"Wake Word Error: {e}"
        )

        return False