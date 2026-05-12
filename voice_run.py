from tools.voice_input import listen
from core.agent import run_agent

print("🎤 Anex Voice Mode Activated... (say 'exit' to stop)\n")

while True:
    text = listen()

    if not text:
        continue

    print("You:", text)

    if "exit" in text.lower():
        print("👋 Exiting voice mode...")
        break

    response = run_agent(text)

    print("Anex:", response)