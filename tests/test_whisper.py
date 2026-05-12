import whisper
import speech_recognition as sr
import tempfile
import os
import re

from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

# =====================================
# 🧠 LOAD WHISPER
# =====================================

print("🧠 Loading ANEX Speech Brain...")

model = whisper.load_model("small")

print("✅ Whisper Loaded\n")

# =====================================
# 🎤 MICROPHONE
# =====================================

recognizer = sr.Recognizer()

mic = sr.Microphone()

# =====================================
# 🌍 SUPPORTED LANGUAGES
# =====================================

SUPPORTED = [
    "en",
    "hi",
    "mr"
]

# =====================================
# 🔤 ROMANIZE TEXT
# =====================================

def romanize_text(text):

    try:

        return transliterate(
            text,
            sanscript.DEVANAGARI,
            sanscript.ITRANS
        )

    except:

        return text

# =====================================
# 🧹 CLEAN TEXT
# =====================================

def clean_text(text):

    text = text.strip()

    text = re.sub(r"\s+", " ", text)

    return text

# =====================================
# 🚀 MAIN LOOP
# =====================================

with mic as source:

    print("🎤 Calibrating microphone...\n")

    recognizer.adjust_for_ambient_noise(
        source,
        duration=2
    )

    print("✅ ANEX listening ready")
    print("🧠 Hinglish + English optimized\n")

    while True:

        try:

            print("🎧 Listening...")

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

            print("🧠 Understanding speech...")

            # =====================================
            # SAVE AUDIO
            # =====================================

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".wav"
            ) as temp_audio:

                temp_audio.write(
                    audio.get_wav_data()
                )

                temp_path = temp_audio.name

            # =====================================
            # WHISPER
            # =====================================

            result = model.transcribe(
                temp_path,
                fp16=False
            )

            text = result["text"]

            language = result["language"]

            # =====================================
            # LANGUAGE FILTER
            # =====================================

            if language not in SUPPORTED:

                print(f"⚠️ Unsupported language detected: {language}")

                print("🧠 Converting to Hinglish mode...\n")

            # =====================================
            # CLEANUP
            # =====================================

            text = romanize_text(text)

            text = clean_text(text)

            # =====================================
            # IGNORE EMPTY
            # =====================================

            if len(text) < 2:

                print("🤷 Empty speech\n")

                continue

            # =====================================
            # OUTPUT
            # =====================================

            print(f"\n🌍 LANGUAGE: {language}")

            print(f"👂 FINAL TEXT:")
            print(text)

            print("\n=========================\n")

            # cleanup
            os.remove(temp_path)

        except sr.WaitTimeoutError:

            print("⌛ No speech detected\n")

        except Exception as e:

            print("❌ ERROR:", e)