from tools.wake_word import listen_for_wake_word
from tools.voice_input import listen

from core.agent import run_agent

print("🧠 ANEX LIVE SYSTEM STARTED")

while True:

    try:

        wake = listen_for_wake_word()

        if wake:

            print("⚡ ANEX Activated")

            text = listen()

            if text:

                response = run_agent(text)

                print("\n🤖 ANEX:", response)

    except KeyboardInterrupt:

        print("🛑 ANEX stopped")

        break