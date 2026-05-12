import time
from queue import Queue
from threading import Thread

from core.logger import logger


class TaskScheduler:

    def __init__(self):

        self.task_queue = Queue()

        self.running = False

    def add_task(self, task_name, task_function):

        self.task_queue.put(
            (task_name, task_function)
        )

        logger.info(
            f"Task Added: {task_name}"
        )

    def worker(self):

        logger.info(
            "Scheduler Worker Started"
        )

        while self.running:

            if not self.task_queue.empty():

                task_name, task_function = (
                    self.task_queue.get()
                )

                logger.info(
                    f"Executing Task: {task_name}"
                )

                try:

                    task_function()

                    logger.info(
                        f"Task Completed: {task_name}"
                    )

                except Exception as e:

                    logger.error(
                        f"Task Failed: "
                        f"{task_name} | {e}"
                    )

            time.sleep(0.1)

    def start(self):

        if not self.running:

            self.running = True

            thread = Thread(
                target=self.worker,
                daemon=True
            )

            thread.start()

            logger.info(
                "Scheduler Started"
            )

    def stop(self):

        self.running = False

        logger.info(
            "Scheduler Stopped"
        )


# Shared scheduler instance
scheduler = TaskScheduler()