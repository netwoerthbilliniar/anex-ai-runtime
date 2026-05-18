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
# GATEKEEPER AGENT
# ==========================================

class GatekeeperAgent:

    def __init__(self):

        self.name = "Gatekeeper"

        # ==========================================
        # ADDED -> SECURITY LOGS
        # ==========================================

        self.security_history = []

        # ==========================================
        # ADDED -> PERMISSION CACHE
        # ==========================================

        self.allowed_tasks = []

        logging.info(
            "[GATEKEEPER] Agent Initialized"
        )

    # ==========================================
    # UNIVERSAL RUN METHOD
    # ==========================================

    def run(self, task):

        logging.info(
            f"[GATEKEEPER] Checking Permissions For: {task}"
        )

        # ==========================================
        # ADDED -> START TIMER
        # ==========================================

        start_time = time.time()

        time.sleep(2)

        # ==========================================
        # ADDED -> RANDOM PERMISSION DECISION
        # ==========================================

        permission_granted = random.choice(
            [True, False]
        )

        # ==========================================
        # CHANGED -> CONDITIONAL SECURITY RESULT
        # ==========================================

        if permission_granted:

            status = "approved"

            output = (
                f"Permission granted for: {task}"
            )

            # ==========================================
            # ADDED -> CACHE ALLOWED TASK
            # ==========================================

            self.allowed_tasks.append(task)

            logging.info(
                "[GATEKEEPER] Permission Granted"
            )

        else:

            status = "WAIT_FOR_PERMISSION"

            output = (
                f"Permission required for: {task}"
            )

            logging.warning(
                "[GATEKEEPER] Permission Required"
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
            "agent": "Gatekeeper",
            "status": status,
            "task": task,
            "output": output,
            "execution_time": execution_time,
            "approved_tasks": len(
                self.allowed_tasks
            )
        }

        # ==========================================
        # ADDED -> SAVE SECURITY HISTORY
        # ==========================================

        self.security_history.append(result)

        return result

    # ==========================================
    # ADDED -> VIEW SECURITY HISTORY
    # ==========================================

    def get_security_history(self):

        return self.security_history

    # ==========================================
    # ADDED -> VIEW APPROVED TASKS
    # ==========================================

    def get_approved_tasks(self):

        return self.allowed_tasks


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    agent = GatekeeperAgent()

    result = agent.run(
        "Access screen capture system"
    )

    print("\nRESULT:\n")

    print(result)

    # ==========================================
    # ADDED -> PRINT SECURITY HISTORY
    # ==========================================

    print("\nSECURITY HISTORY:\n")

    print(agent.get_security_history())

    # ==========================================
    # ADDED -> PRINT APPROVED TASKS
    # ==========================================

    print("\nAPPROVED TASKS:\n")

    print(agent.get_approved_tasks())