import time

from core.logger import logger


class StateManager:

    def __init__(self):

        self.state = {

            "system_mode": "idle",

            "voice_active": False,

            "vision_active": False,

            "brain_active": False,

            "scheduler_active": False,

            "active_agent": None,

            "last_user_input": None,

            "last_response": None,

            "runtime_health": "stable",

            "errors": [],

            "tasks_running": [],

            "startup_time": time.time()
        }

        logger.info(
            "State Manager Initialized"
        )

    # ============================================
    # SET STATE
    # ============================================

    def set(self, key, value):

        self.state[key] = value

        logger.info(
            f"[STATE] {key} = {value}"
        )

    # ============================================
    # GET STATE
    # ============================================

    def get(self, key):

        return self.state.get(key)

    # ============================================
    # ADD ERROR
    # ============================================

    def add_error(self, error):

        self.state["errors"].append(error)

        logger.error(
            f"[STATE ERROR] {error}"
        )

    # ============================================
    # ADD TASK
    # ============================================

    def add_task(self, task):

        self.state["tasks_running"].append(task)

        logger.info(
            f"[TASK ADDED] {task}"
        )

    # ============================================
    # REMOVE TASK
    # ============================================

    def remove_task(self, task):

        if task in self.state["tasks_running"]:

            self.state["tasks_running"].remove(task)

            logger.info(
                f"[TASK REMOVED] {task}"
            )

    # ============================================
    # FULL SNAPSHOT
    # ============================================

    def snapshot(self):

        return self.state


# Shared Instance
state_manager = StateManager()