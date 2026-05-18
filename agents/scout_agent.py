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
# SCOUT AGENT
# ==========================================

class ScoutAgent:

    def __init__(self):

        self.name = "Scout"

        # ==========================================
        # ADDED -> RESEARCH MEMORY
        # ==========================================

        self.research_history = []

        # ==========================================
        # ADDED -> KNOWLEDGE DATABASE
        # ==========================================

        self.knowledge_base = {}

        logging.info(
            "[SCOUT] Agent Initialized"
        )

    # ==========================================
    # UNIVERSAL RUN METHOD
    # ==========================================

    def run(self, task):

        logging.info(
            f"[SCOUT] Researching: {task}"
        )

        # ==========================================
        # ADDED -> START TIMER
        # ==========================================

        start_time = time.time()

        time.sleep(2)

        # ==========================================
        # ADDED -> SIMULATED RESEARCH SOURCES
        # ==========================================

        fake_sources = [
            "OpenCV Documentation",
            "TensorFlow OCR Guide",
            "PyTorch Vision Docs",
            "Tesseract OCR Research",
            "Computer Vision Journal"
        ]

        selected_sources = random.sample(
            fake_sources,
            3
        )

        # ==========================================
        # ADDED -> RESEARCH CONFIDENCE SCORE
        # ==========================================

        confidence_score = round(
            random.uniform(0.70, 0.99),
            2
        )

        # ==========================================
        # ADDED -> GENERATED SUMMARY
        # ==========================================

        summary = (
            f"Research suggests optimized methods "
            f"for: {task}"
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
            "agent": "Scout",
            "status": "completed",
            "task": task,
            "output": summary,
            "sources": selected_sources,
            "confidence_score": confidence_score,
            "execution_time": execution_time
        }

        # ==========================================
        # ADDED -> SAVE TO KNOWLEDGE BASE
        # ==========================================

        self.knowledge_base[task] = result

        # ==========================================
        # ADDED -> SAVE RESEARCH HISTORY
        # ==========================================

        self.research_history.append(result)

        logging.info(
            "[SCOUT] Research Completed"
        )

        return result

    # ==========================================
    # ADDED -> GET RESEARCH HISTORY
    # ==========================================

    def get_history(self):

        return self.research_history

    # ==========================================
    # ADDED -> GET KNOWLEDGE BASE
    # ==========================================

    def get_knowledge_base(self):

        return self.knowledge_base


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    agent = ScoutAgent()

    result = agent.run(
        "Best OCR methods for AI vision"
    )

    print("\nRESULT:\n")

    print(result)

    # ==========================================
    # ADDED -> PRINT HISTORY
    # ==========================================

    print("\nRESEARCH HISTORY:\n")

    print(agent.get_history())

    # ==========================================
    # ADDED -> PRINT KNOWLEDGE BASE
    # ==========================================

    print("\nKNOWLEDGE BASE:\n")

    print(agent.get_knowledge_base())