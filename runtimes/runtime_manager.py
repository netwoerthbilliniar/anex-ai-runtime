from threading import Thread

from core.logger import logger
from core.scheduler import scheduler

from runtimes.voice_runtime import (
    start_voice_runtime
)

from runtimes.live_runtime import (
    start_live_monitor
)


class RuntimeManager:

    def __init__(self):

        self.systems = {}

        logger.info(
            "Runtime Manager Initialized"
        )

    def register_system(
        self,
        system_name,
        start_function,
        stop_function=None
    ):

        self.systems[system_name] = {
            "start": start_function,
            "stop": stop_function,
            "status": "registered"
        }

        logger.info(
            f"System Registered: "
            f"{system_name}"
        )

    def start_system(self, system_name):

        if system_name in self.systems:

            try:

                self.systems[system_name][
                    "start"
                ]()

                self.systems[system_name][
                    "status"
                ] = "running"

                logger.info(
                    f"System Started: "
                    f"{system_name}"
                )

            except Exception as e:

                self.systems[system_name][
                    "status"
                ] = "failed"

                logger.error(
                    f"Failed To Start "
                    f"{system_name}: {e}"
                )

    def stop_system(self, system_name):

        if system_name in self.systems:

            stop_function = self.systems[
                system_name
            ]["stop"]

            if stop_function:

                stop_function()

            self.systems[system_name][
                "status"
            ] = "stopped"

            logger.info(
                f"System Stopped: "
                f"{system_name}"
            )

    def get_status(self):

        return self.systems


# Shared runtime manager
runtime_manager = RuntimeManager()


# =========================
# RUNTIME STARTERS
# =========================

def start_voice_system():

    Thread(
        target=start_voice_runtime,
        daemon=True
    ).start()


def start_monitor_system():

    Thread(
        target=start_live_monitor,
        daemon=True
    ).start()


# =========================
# START ALL RUNTIMES
# =========================

def start_all_runtimes():

    logger.info(
        "Starting All ANEX Runtimes"
    )

    # Register systems
    runtime_manager.register_system(
        "scheduler",
        scheduler.start,
        scheduler.stop
    )

    runtime_manager.register_system(
        "voice_runtime",
        start_voice_system
    )

    runtime_manager.register_system(
        "live_monitor",
        start_monitor_system
    )

    # Start systems
    runtime_manager.start_system(
        "scheduler"
    )

    runtime_manager.start_system(
        "voice_runtime"
    )

    runtime_manager.start_system(
        "live_monitor"
    )

    logger.info(
        "All Runtimes Active"
    )