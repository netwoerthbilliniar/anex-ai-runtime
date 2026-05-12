import time

from core.brain_loop import (
    brain_loop
)

from core.context_bus import (
    context_bus
)

from core.state_manager import (
    state_manager
)

# ============================================
# FAKE DATA
# ============================================

context_bus.set(
    "last_user_input",
    "Can you see the screen?"
)

state_manager.set(
    "active_agent",
    "vision"
)

# ============================================
# START BRAIN
# ============================================

brain_loop.start()

# ============================================
# KEEP ALIVE
# ============================================

while True:

    time.sleep(1)