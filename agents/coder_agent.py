import logging
import time
import random

# ==========================================
# LOGGING
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# ==========================================
# CODER AGENT
# ==========================================

class CoderAgent:

    def __init__(self):

        self.name = "Coder"

        # ==========================================
        # ADDED -> TASK HISTORY
        # ==========================================

        self.completed_tasks = []

        # ==========================================
        # ADDED -> RETRY COUNTER
        # ==========================================

        self.retry_count = 0

        logging.info("[CODER] Agent Initialized")

    # ==========================================
    # UNIVERSAL RUN METHOD
    # ==========================================

    def run(self, task):

        logging.info(
            f"[CODER] Implementing: {task}"
        )

        # ==========================================
        # ADDED -> START TIMER
        # ==========================================

        start_time = time.time()

        time.sleep(2)

        # ==========================================
        # ADDED -> RANDOM SUCCESS/FAIL
        # ==========================================

        coding_success = random.choice(
            [True, True, True, False]
        )

        # ==========================================
        # CHANGED -> CONDITIONAL RESULT
        # ==========================================

        if coding_success:

            status = "completed"

            output = (
                f"Implementation completed for: {task}"
            )

            generated_code = (
                "# Example generated module\n"
                "def process():\n"
                "    return 'Task Executed'"
            )

            logging.info(
                "[CODER] Task Completed"
            )

        else:

            status = "failed"

            output = (
                f"Implementation failed for: {task}"
            )

            generated_code = None

            # ==========================================
            # ADDED -> RETRY TRACKING
            # ==========================================

            self.retry_count += 1

            logging.warning(
                "[CODER] Implementation Failed"
            )

        # ==========================================
        # ADDED -> EXECUTION TIME
        # ==========================================

        execution_time = round(
            time.time() - start_time,
            2
        )

        # ==========================================
        # CHANGED -> ADVANCED RESULT OBJECT
        # ==========================================

        result = {
            "agent": "Coder",
            "status": status,
            "task": task,
            "output": output,
            "generated_code": generated_code,
            "execution_time": execution_time,
            "retry_count": self.retry_count
        }

        # ==========================================
        # ADDED -> SAVE HISTORY
        # ==========================================

        self.completed_tasks.append(result)

        return result

    # ==========================================
    # ADDED -> HISTORY VIEWER
    # ==========================================

    def get_history(self):

        return self.completed_tasks


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    agent = CoderAgent()

    result = agent.run(
        "Build OCR pipeline"
    )

    print("\nRESULT:\n")

    print(result)

    # ==========================================
    # ADDED -> PRINT HISTORY
    # ==========================================

    print("\nTASK HISTORY:\n")

    print(agent.get_history())