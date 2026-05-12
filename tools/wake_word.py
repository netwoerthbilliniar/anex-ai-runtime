import speech_recognition as sr
import difflib
import time


# ============================================
# 🎤 RECOGNIZER SETUP
# ============================================

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8
recognizer.phrase_threshold = 0.3
recognizer.non_speaking_duration = 0.5


# ============================================
# 🧠 ACTIVATION COOLDOWN
# ============================================

last_activation = 0

COOLDOWN = 7


# ============================================
# 🧠 WAKE WORDS
# ============================================

WAKE_WORDS = [

    # =========================================
    # 🎯 PRIMARY
    # =========================================

    "anex",
    "hey anex",
    "hello anex",
    "hi anex",

    # =========================================
    # 🧠 COMMON MISDETECTIONS
    # =========================================

    "alex",
    "hey alex",
    "hello alex",

    "nx",
    "n x",
    "enex",
    "annex",

    # =========================================
    # 🧠 HINGLISH PHONETIC
    # =========================================

    "aniya",
    "ania",
    "anya",
    "ana",
    "anaa",

    "naina",
    "hai na",
    "haina",

    "navo",
    "navoo",
    "navoooo",
    "navu",

    "navi",
    "nave",
    "navwa",
    "navva",

    # =========================================
    # 🧠 EXTREME FUZZY CASES
    # =========================================

    "annn",
    "aneo",
    "anoo",
    "ano",
]


# ============================================
# 🧠 SMART MATCH FUNCTION
# ============================================

def is_wake_match(text):

    text = text.lower().strip()

    # ========================================
    # 🎯 DIRECT MATCH
    # ========================================

    for wake in WAKE_WORDS:

        if wake in text:

            return True

    # ========================================
    # 🧠 FUZZY MATCH
    # ========================================

    for wake in WAKE_WORDS:

        similarity = difflib.SequenceMatcher(
            None,
            text,
            wake
        ).ratio()

        if similarity > 0.72:

            return True

    return False


# ============================================
# 🎧 MAIN WAKE DETECTOR
# ============================================

def detect_wake_word():

    global last_activation

    try:

        # ====================================
        # 🧠 COOLDOWN CHECK
        # ====================================

        current_time = time.time()

        if current_time - last_activation < COOLDOWN:

            remaining = int(
                COOLDOWN - (
                    current_time - last_activation
                )
            )

            print(
                f"🧠 Cooldown active... {remaining}s"
            )

            time.sleep(1)

            return False

        # ====================================
        # 🎤 MICROPHONE INPUT
        # ====================================

        with sr.Microphone() as source:

            print("🎧 Passive listening...")

            # ====================================
            # 🔥 AMBIENT NOISE ADJUSTMENT
            # ====================================

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            # ====================================
            # 🎤 LISTEN
            # ====================================

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=4
            )

        print("🧠 Processing wake word...")

        # ========================================
        # 🌍 SPEECH RECOGNITION
        # ========================================

        text = recognizer.recognize_google(audio)

        print(f"👂 Heard: {text}")

        # ========================================
        # 🧠 WAKE MATCH CHECK
        # ========================================

        if is_wake_match(text):

            print("⚡ Wake word matched")

            # ====================================
            # 🧠 SAVE ACTIVATION TIME
            # ====================================

            last_activation = time.time()

            return True

        return False

    # ============================================
    # ⌛ NO SPEECH
    # ============================================

    except sr.WaitTimeoutError:

        print("⌛ No speech detected")

        return False

    # ============================================
    # 🤷 UNKNOWN SPEECH
    # ============================================

    except sr.UnknownValueError:

        print("🤷 Could not understand")

        return False

    # ============================================
    # 🌐 API ERROR
    # ============================================

    except sr.RequestError as e:

        print("🌐 Speech API Error:", e)

        return False

    # ============================================
    # ❌ OTHER ERRORS
    # ============================================

    except Exception as e:

        print("❌ Wake Error:", e)

        time.sleep(1)

        return False