import time

from core.recovery import runtime_recovery


# ============================================
# FAKE SYSTEM
# ============================================

def fake_runtime():

    print("Fake Runtime Started")

    time.sleep(3)

    print("Fake Runtime Crashed")


# ============================================
# REGISTER
# ============================================

runtime_recovery.register_system(
    "fake_runtime",
    fake_runtime
)

# ============================================
# START
# ============================================

runtime_recovery.start_system(
    "fake_runtime"
)

runtime_recovery.start()

# ============================================
# KEEP MAIN THREAD ALIVE
# ============================================

while True:

    time.sleep(1)