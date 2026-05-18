import logging

from agents.architect_agent import ArchitectAgent
from agents.coder_agent import CoderAgent
from agents.auditor_agent import AuditorAgent
from agents.scout_agent import ScoutAgent
from agents.gatekeeper_agent import GatekeeperAgent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# ==========================================
# HIVE QUEEN
# ==========================================

class HiveQueen:

    def __init__(self):

        logging.info("[HIVE] Queen Initialized")

        # ==========================================
        # LOAD AGENTS
        # ==========================================

        self.architect = ArchitectAgent()
        self.coder = CoderAgent()
        self.auditor = AuditorAgent()
        self.scout = ScoutAgent()
        self.gatekeeper = GatekeeperAgent()

    # ==========================================
    # PROCESS GOAL
    # ==========================================

    def process_goal(self, goal):

        logging.info(f"[HIVE] New Goal: {goal}")

        # ==========================================
        # SCOUT RESEARCH
        # ==========================================

        scout_result = self.scout.execute(goal)

        print("\n===================================")
        print("SCOUT RESULT")
        print("===================================")
        print(scout_result)

        # ==========================================
        # ARCHITECT
        # ==========================================

        architect_result = self.architect.execute(goal)

        print("\n===================================")
        print("ARCHITECT RESULT")
        print("===================================")
        print(architect_result)

        # ==========================================
        # GATEKEEPER
        # ==========================================

        gatekeeper_result = self.gatekeeper.execute(
            goal,
            requires_approval=True
        )

        print("\n===================================")
        print("GATEKEEPER RESULT")
        print("===================================")
        print(gatekeeper_result)

        # ==========================================
        # STOP IF PERMISSION NEEDED
        # ==========================================

        if gatekeeper_result["status"] == "WAIT_FOR_PERMISSION":

            print("\n[WAIT_FOR_PERMISSION]")
            print("User approval required.")
            return

        # ==========================================
        # CODER
        # ==========================================

        coder_result = self.coder.execute(goal)

        print("\n===================================")
        print("CODER RESULT")
        print("===================================")
        print(coder_result)

        # ==========================================
        # AUDITOR
        # ==========================================

        auditor_result = self.auditor.execute(goal)

        print("\n===================================")
        print("AUDITOR RESULT")
        print("===================================")
        print(auditor_result)

        # ==========================================
        # FEEDBACK LOOP
        # ==========================================

        if auditor_result["status"] == "failed":

            print("\n[AUDITOR] Bug Found")
            print("[HIVE] Sending Back To Coder\n")

            retry_result = self.coder.execute(
                f"Fix bugs in: {goal}"
            )

            print("\n===================================")
            print("CODER RETRY RESULT")
            print("===================================")
            print(retry_result)

        else:

            print("\n[HIVE] System Validated Successfully")


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    queen = HiveQueen()

    queen.process_goal(
        "Build autonomous AI vision system"
    )