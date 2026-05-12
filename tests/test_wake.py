from tools.wake_word import detect_wake_word


print("\n🧠 ANEX Wake System Started\n")


while True:

    wake = detect_wake_word()

    if wake:

        print("\n🚀 ANEX ACTIVATED\n")