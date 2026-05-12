from threading import Thread

from runtimes.voice_runtime import start_voice_runtime
from runtimes.live_runtime import start_live_monitor


def start_all_runtimes():

    print("🚀 Starting ANEX runtimes...")

    Thread(
        target=start_voice_runtime,
        daemon=True
    ).start()

    Thread(
        target=start_live_monitor,
        daemon=True
    ).start()

    print("✅ All runtimes active.")