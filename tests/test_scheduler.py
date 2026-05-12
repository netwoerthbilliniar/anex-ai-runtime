import time

from core.scheduler import scheduler


def task_one():

    print("Running Task One")


def task_two():

    print("Running Task Two")


# Start scheduler
scheduler.start()


# Add tasks
scheduler.add_task(
    "Task One",
    task_one
)

scheduler.add_task(
    "Task Two",
    task_two
)


# Wait to execute
time.sleep(2)


# Stop scheduler
scheduler.stop()