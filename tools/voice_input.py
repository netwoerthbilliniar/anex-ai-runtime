import speech_recognition as sr
import whisper
import tempfile
import os


# ============================================
# 🧠 LOAD WHISPER MODEL
# ============================================

print("🧠 Loading Whisper Brain...")

model = whisper.load_model("base")

print("✅ Whisper Ready")


# ============================================
# 🎤 SPEECH RECOGNIZER
# ============================================

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True


# ============================================
# 🎤 LISTEN FOR COMMAND
# ============================================

def listen_for_command():

    try:

        with sr.Microphone() as source:

            print("\n🎤 Listening for command...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

        print("🧠 Understanding...")

        # ====================================
        # 💾 SAVE TEMP AUDIO
        # ====================================

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as temp_audio:

            temp_audio.write(audio.get_wav_data())

            temp_path = temp_audio.name

        # ====================================
        # 🧠 WHISPER TRANSCRIBE
        # ====================================

        result = model.transcribe(
            temp_path,
            fp16=False
        )

        text = result["text"].strip()

        language = result["language"]

        # ====================================
        # 🧹 CLEANUP
        # ====================================

        os.remove(temp_path)

        # ====================================
        # 📢 DEBUG
        # ====================================

        print(f"\n🌍 LANGUAGE: {language}")

        print(f"👂 COMMAND: {text}")

        # ====================================
        # ✅ EMPTY CHECK
        # ====================================

        if not text:

            return None

        return text

    # ============================================
    # ⌛ NO SPEECH
    # ============================================

    except sr.WaitTimeoutError:

        print("⌛ No command detected")

        return None

    # ============================================
    # ❌ ERROR
    # ============================================

    except Exception as e:

        print("❌ Voice Input Error:", e)

        return None