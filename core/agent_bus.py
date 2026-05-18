import logging
import queue
import threading
import time
import json

# ==========================================
# REAL AGENT IMPORTS
# ==========================================

from agents.architect_agent import ArchitectAgent
from agents.coder_agent import CoderAgent
from agents.auditor_agent import AuditorAgent
from agents.scout_agent import ScoutAgent
from agents.gatekeeper_agent import GatekeeperAgent

# ==========================================
# LOGGING
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# ==========================================
# AGENT BUS
# ==========================================

class AgentBus:

    def __init__(self):

        # Registered agents
        self.agents = {}

        # Shared memory
        self.shared_memory = {}

        # Task queue
        self.task_queue = queue.Queue()

        # Results storage
        self.results = {}

        # Status tracking
        self.agent_status = {}

        # Task history
        self.task_history = []

        logging.info("[BUS] Agent Bus Initialized")

    # ==========================================
    # REGISTER AGENT
    # ==========================================

    def register_agent(self, name, agent_object):

        self.agents[name] = agent_object

        self.agent_status[name] = "idle"

        logging.info(f"[BUS] Registered Agent: {name}")

    # ==========================================
    # SEND TASK
    # ==========================================

    def send_task(self, agent_name, task):

        if agent_name not in self.agents:

            logging.error(
                f"[BUS] Agent Not Found: {agent_name}"
            )
            return

        payload = {
            "agent": agent_name,
            "task": task,
            "timestamp": time.time()
        }

        self.task_queue.put(payload)

        logging.info(
            f"[BUS] Task Sent -> {agent_name}: {task}"
        )

    # ==========================================
    # PROCESS TASKS
    # ==========================================

    def process_tasks(self):

        while True:

            try:

                if not self.task_queue.empty():

                    item = self.task_queue.get()

                    agent_name = item["agent"]
                    task = item["task"]

                    agent = self.agents[agent_name]

                    # ==========================================
                    # UPDATE STATUS
                    # ==========================================

                    self.agent_status[agent_name] = "working"

                    logging.info(
                        f"[BUS] Executing -> {agent_name}"
                    )

                    # ==========================================
                    # RUN AGENT WITH BUS ACCESS
                    # ==========================================

                    result = agent.run(task, self)

                    # ==========================================
                    # STORE RESULT
                    # ==========================================

                    self.results[agent_name] = result

                    # ==========================================
                    # STORE TASK HISTORY
                    # ==========================================

                    self.task_history.append({

                        "agent": agent_name,
                        "task": task,
                        "result": result,
                        "timestamp": time.time()
                    })

                    # ==========================================
                    # UPDATE SHARED MEMORY
                    # ==========================================

                    self.write_memory(
                        f"{agent_name}_last_result",
                        result
                    )

                    # ==========================================
                    # AUTO RECOVERY
                    # ==========================================

                    if (
                        agent_name == "Auditor"
                        and result["status"] == "failed"
                    ):

                        logging.warning(
                            "[BUS] Auditor Found Issue"
                        )

                        self.send_task(
                            "Coder",
                            f"Fix issue from audit: {task}"
                        )

                    # ==========================================
                    # GATEKEEPER BLOCK
                    # ==========================================

                    if (
                        agent_name == "Gatekeeper"
                        and result["status"] == "WAIT_FOR_PERMISSION"
                    ):

                        logging.warning(
                            "[BUS] Waiting For User Permission"
                        )

                    # ==========================================
                    # IDLE STATUS
                    # ==========================================

                    self.agent_status[agent_name] = "idle"

                    logging.info(
                        f"[BUS] Completed -> {agent_name}"
                    )

            except Exception as e:

                self.agent_status[agent_name] = "error"

                logging.error(
                    f"[BUS ERROR] {agent_name}: {e}"
                )

            time.sleep(0.1)

    # ==========================================
    # SHARED MEMORY
    # ==========================================

    def write_memory(self, key, value):

        self.shared_memory[key] = value

        logging.info(
            f"[MEMORY] Updated -> {key}"
        )

    def read_memory(self, key):

        return self.shared_memory.get(key)

    # ==========================================
    # GET RESULT
    # ==========================================

    def get_result(self, agent_name):

        return self.results.get(agent_name)

    # ==========================================
    # GET ALL RESULTS
    # ==========================================

    def get_all_results(self):

        return self.results

    # ==========================================
    # GET ACTIVE AGENTS
    # ==========================================

    def get_active_agents(self):

        return self.agent_status

    # ==========================================
    # BROADCAST TASK
    # ==========================================

    def broadcast(self, task):

        logging.info(
            f"[BUS] Broadcasting: {task}"
        )

        for agent_name in self.agents:

            self.send_task(agent_name, task)

    # ==========================================
    # START BUS
    # ==========================================

    def start(self):

        worker = threading.Thread(
            target=self.process_tasks,
            daemon=True
        )

        worker.start()

        logging.info(
            "[BUS] Processing Thread Started"
        )

# ==========================================
# TEST SYSTEM
# ==========================================

if __name__ == "__main__":

    # ==========================================
    # CREATE BUS
    # ==========================================

    bus = AgentBus()

    # ==========================================
    # CREATE AGENTS
    # ==========================================

    architect = ArchitectAgent()
    coder = CoderAgent()
    auditor = AuditorAgent()
    scout = ScoutAgent()
    gatekeeper = GatekeeperAgent()

    # ==========================================
    # REGISTER AGENTS
    # ==========================================

    bus.register_agent("Architect", architect)
    bus.register_agent("Coder", coder)
    bus.register_agent("Auditor", auditor)
    bus.register_agent("Scout", scout)
    bus.register_agent("Gatekeeper", gatekeeper)

    # ==========================================
    # START BUS
    # ==========================================

    bus.start()

    # ==========================================
    # START MAIN TASK
    # ==========================================

    bus.send_task(
        "Scout",
        "Research best OCR pipeline"
    )

    # ==========================================
    # LIVE MONITOR
    # ==========================================

    while True:

        print("\n===================================")
        print("ACTIVE AGENTS")
        print("===================================")

        print(json.dumps(
            bus.get_active_agents(),
            indent=4
        ))

        print("\n===================================")
        print("RESULTS")
        print("===================================")

        print(json.dumps(
            bus.get_all_results(),
            indent=4
        ))

        print("\n===================================")
        print("SHARED MEMORY")
        print("===================================")

        print(json.dumps(
            bus.shared_memory,
            indent=4,
            default=str
        ))

        print("\n===================================")
        print("TASK HISTORY")
        print("===================================")

        print(json.dumps(
            bus.task_history,
            indent=4,
            default=str
        ))

        time.sleep(3)