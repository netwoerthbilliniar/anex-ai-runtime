import logging
import time

# ==========================================
# LOGGING
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# ==========================================
# ARCHITECT AGENT
# ==========================================

class ArchitectAgent:

    def __init__(self):

        self.name = "Architect"

        logging.info(
            "[ARCHITECT] Agent Initialized"
        )

    # ==========================================
    # UNIVERSAL RUN METHOD
    # ==========================================

    def run(self, task, bus):

        logging.info(
            f"[ARCHITECT] Working On: {task}"
        )

        # ==========================================
        # READ MEMORY
        # ==========================================

        scout_result = bus.read_memory(
            "Scout_last_result"
        )

        if scout_result:

            logging.info(
                "[ARCHITECT] Using Scout Research"
            )

        # ==========================================
        # SIMULATE WORK
        # ==========================================

        time.sleep(2)

        # ==========================================
        # CREATE RESULT
        # ==========================================

        result = {

            "agent": "Architect",

            "status": "completed",

            "output":
            f"System design created for: {task}"
        }

        # ==========================================
        # STORE MEMORY
        # ==========================================

        bus.write_memory(
            "architecture_design",
            result
        )

        # ==========================================
        # AUTO SEND TASK TO CODER
        # ==========================================

        bus.send_task(

            "Coder",

            "Implement architecture module"
        )

        logging.info(
            "[ARCHITECT] Sent Task -> Coder"
        )

        logging.info(
            "[ARCHITECT] Task Completed"
        )

        return result

# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    print(
        "\nRun This Agent Through agent_bus.py\n"
    )