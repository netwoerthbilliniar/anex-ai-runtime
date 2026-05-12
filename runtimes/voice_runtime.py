from tools.wake_word import detect_wake_word

from tools.voice_input import (
    listen_for_command,
    speak
)

from core.neural_engine import neural_engine

from core.logger import logger


WAKE_WORDS = [
    "anex",
    "hello anex",
    "wake up anex"
]


def start_voice_runtime():

    print("=" * 50)
    print("ANEX Voice Runtime Started")
    print("=" * 50)

    logger.info(
        "Voice Runtime Started"
    )

    while True:

        try:

            print("\n[SYSTEM] Passive listening active...")

            wake_detected = detect_wake_word(
                WAKE_WORDS
            )

            if not wake_detected:

                continue

            speak("Yes, I am listening.")

            command = listen_for_command()

            if not command:

                continue

            print(
                f"\n[USER]: {command}"
            )

            response = neural_engine.process(
                command
            )

            print(
                f"\n[ANEX]: {response}"
            )

            speak(response)

        except KeyboardInterrupt:

            logger.warning(
                "Voice Runtime Stopped"
            )

            break

        except Exception as e:

            logger.error(
                f"Voice Runtime Error: {e}"
            )

            speak(
                "An error occurred."
            )