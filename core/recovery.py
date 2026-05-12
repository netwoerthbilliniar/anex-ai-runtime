import time
import threading

from core.logger import logger


class RuntimeRecovery:

    def __init__(self):

        self.systems = {}

        self.max_retries = 3

        self.monitor_running = False

    # ============================================
    # REGISTER SYSTEM
    # ============================================

    def register_system(
        self,
        name,
        start_function
    ):

        self.systems[name] = {

            "start_function": start_function,

            "thread": None,

            "retries": 0,

            "status": "stopped"
        }

        logger.info(
            f"[RECOVERY] Registered System: {name}"
        )

    # ============================================
    # START SYSTEM
    # ============================================

    def start_system(self, name):

        system = self.systems[name]

        try:

            thread = threading.Thread(
                target=system["start_function"],
                daemon=True
            )

            thread.start()

            system["thread"] = thread

            system["status"] = "running"

            logger.info(
                f"[RECOVERY] Started System: {name}"
            )

        except Exception as e:

            logger.error(
                f"[RECOVERY] Failed To Start "
                f"{name}: {e}"
            )

    # ============================================
    # MONITOR LOOP
    # ============================================

    def monitor_loop(self):

        logger.info(
            "[RECOVERY] Monitor Started"
        )

        while self.monitor_running:

            for name, system in self.systems.items():

                thread = system["thread"]

                if thread is None:
                    continue

                if not thread.is_alive():

                    logger.warning(
                        f"[RECOVERY] Crash Detected: {name}"
                    )

                    system["status"] = "crashed"

                    retries = system["retries"]

                    if retries < self.max_retries:

                        system["retries"] += 1

                        logger.info(
                            f"[RECOVERY] Restarting "
                            f"{name} "
                            f"(Attempt "
                            f"{system['retries']})"
                        )

                        self.start_system(name)

                    else:

                        logger.error(
                            f"[RECOVERY] Max Retries "
                            f"Reached For {name}"
                        )

                        system["status"] = "failed"

            time.sleep(2)

    # ============================================
    # START RECOVERY
    # ============================================

    def start(self):

        if self.monitor_running:
            return

        self.monitor_running = True

        threading.Thread(
            target=self.monitor_loop,
            daemon=True
        ).start()

    # ============================================
    # STOP RECOVERY
    # ============================================

    def stop(self):

        self.monitor_running = False

        logger.info(
            "[RECOVERY] Monitor Stopped"
        )

    # ============================================
    # GET STATUS
    # ============================================

    def get_status(self):

        return self.systems


# Shared Instance
runtime_recovery = RuntimeRecovery()