import time
import threading

from core.logger import logger
from core.state_manager import state_manager
from core.context_bus import context_bus


class BrainLoop:

    def __init__(self):

        self.running = False

        self.cycle_count = 0

    # ============================================
    # OBSERVE
    # ============================================

    def observe(self):

        last_input = context_bus.get(
            "last_user_input"
        )

        logger.info(
            f"[BRAIN] Observing Input: "
            f"{last_input}"
        )

    # ============================================
    # THINK
    # ============================================

    def think(self):

        active_agent = state_manager.get(
            "active_agent"
        )

        logger.info(
            f"[BRAIN] Thinking With Agent: "
            f"{active_agent}"
        )

    # ============================================
    # HEALTH CHECK
    # ============================================

    def health_check(self):

        logger.info(
            "[BRAIN] Runtime Health Stable"
        )

    # ============================================
    # UPDATE STATE
    # ============================================

    def update_state(self):

        state_manager.set(
            "brain_active",
            True
        )

    # ============================================
    # SINGLE CYCLE
    # ============================================

    def cycle(self):

        self.observe()

        self.think()

        self.health_check()

        self.update_state()

        self.cycle_count += 1

        logger.info(
            f"[BRAIN] Cycle Completed: "
            f"{self.cycle_count}"
        )

    # ============================================
    # MAIN LOOP
    # ============================================

    def run(self):

        logger.info(
            "Brain Loop Started"
        )

        self.running = True

        while self.running:

            try:

                self.cycle()

                time.sleep(3)

            except Exception as e:

                logger.error(
                    f"[BRAIN ERROR] {e}"
                )

    # ============================================
    # START
    # ============================================

    def start(self):

        threading.Thread(
            target=self.run,
            daemon=True
        ).start()

    # ============================================
    # STOP
    # ============================================

    def stop(self):

        self.running = False

        logger.info(
            "Brain Loop Stopped"
        )


# Shared Instance
brain_loop = BrainLoop()