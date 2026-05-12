import speech_recognition as sr
import whisper
import tempfile
import os
import pyttsx3

from core.logger import logger


# ============================================
# LOAD WHISPER
# ============================================

logger.info("Loading Whisper Model")

model = whisper.load_model("base")

logger.info("Whisper Model Ready")


# ============================================
# SPEECH RECOGNIZER
# ============================================

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True


# ============================================
# VOICE ENGINE
# ============================================

engine = pyttsx3.init()

voices = engine.getProperty("voices")

engine.setProperty(
    "voice",
    voices[0].id
)

engine.setProperty(
    "rate",
    170
)


# ============================================
# SPEAK
# ============================================

def speak(text):

    try:

        logger.info(f"Speaking: {text}")

        engine.say(text)

        engine.runAndWait()

    except Exception as e:

        logger.error(
            f"Voice Output Error: {e}"
        )


# ============================================
# LISTEN
# ============================================

def listen_for_command():

    try:

        with sr.Microphone() as source:

            logger.info(
                "Listening for command..."
            )

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

        logger.info(
            "Understanding command..."
        )

        # SAVE TEMP AUDIO

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as temp_audio:

            temp_audio.write(
                audio.get_wav_data()
            )

            temp_path = temp_audio.name

        # WHISPER TRANSCRIBE

        result = model.transcribe(
            temp_path,
            fp16=False
        )

        text = result["text"].strip()

        language = result["language"]

        os.remove(temp_path)

        logger.info(
            f"Language: {language}"
        )

        logger.info(
            f"Command: {text}"
        )

        if not text:

            return None

        return text

    except sr.WaitTimeoutError:

        logger.warning(
            "No command detected"
        )

        return None

    except Exception as e:

        logger.error(
            f"Voice Input Error: {e}"
        )

        return None