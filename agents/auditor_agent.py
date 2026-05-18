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
# AUDITOR AGENT
# ==========================================

class AuditorAgent:

    def __init__(self):

        self.name = "Auditor"

        # ==========================================
        # ADDED -> AUDIT HISTORY
        # ==========================================

        self.audit_history = []

        logging.info("[AUDITOR] Agent Initialized")

    # ==========================================
    # UNIVERSAL RUN METHOD
    # ==========================================

    def run(self, task):

        logging.info(
            f"[AUDITOR] Auditing: {task}"
        )

        # ==========================================
        # ADDED -> TASK START TIME
        # ==========================================

        start_time = time.time()

        time.sleep(2)

        # ==========================================
        # ADDED -> RANDOM PASS/FAIL SIMULATION
        # ==========================================

        audit_passed = random.choice(
            [True, True, True, False]
        )

        # ==========================================
        # CHANGED -> CONDITIONAL RESULT
        # ==========================================

        if audit_passed:

            status = "completed"

            output = (
                f"Validation completed for: {task}"
            )

            logging.info(
                "[AUDITOR] Audit Passed"
            )

        else:

            status = "failed"

            output = (
                f"Issue detected in: {task}"
            )

            logging.warning(
                "[AUDITOR] Problems Found"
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
            "agent": "Auditor",
            "status": status,
            "task": task,
            "output": output,
            "execution_time": execution_time
        }

        # ==========================================
        # ADDED -> SAVE AUDIT HISTORY
        # ==========================================

        self.audit_history.append(result)

        logging.info(
            "[AUDITOR] Audit Completed"
        )

        return result

    # ==========================================
    # ADDED -> GET AUDIT HISTORY
    # ==========================================

    def get_history(self):

        return self.audit_history


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    agent = AuditorAgent()

    result = agent.run(
        "Validate OCR accuracy"
    )

    print("\nRESULT:\n")

    print(result)

    # ==========================================
    # ADDED -> PRINT HISTORY
    # ==========================================

    print("\nAUDIT HISTORY:\n")

    print(agent.get_history())