from core.state_manager import (
    state_manager
)

# ============================================
# UPDATE STATE
# ============================================

state_manager.set(
    "system_mode",
    "active"
)

state_manager.set(
    "voice_active",
    True
)

state_manager.set(
    "active_agent",
    "vision"
)

# ============================================
# TASKS
# ============================================

state_manager.add_task(
    "Vision Scan"
)

state_manager.add_task(
    "Voice Listening"
)

# ============================================
# ERROR
# ============================================

state_manager.add_error(
    "Camera disconnected"
)

# ============================================
# SNAPSHOT
# ============================================

print("\nSYSTEM SNAPSHOT:\n")

snapshot = state_manager.snapshot()

for key, value in snapshot.items():

    print(f"{key}: {value}")