from core.event_bus import event_bus
from core.logger import logger


def handle_user_input(data):

    logger.info(
        f"[EVENT] USER INPUT RECEIVED: {data}"
    )


def handle_vision_update(data):

    logger.info(
        f"[EVENT] Vision Updated: {data}"
    )


# Subscribe listeners
event_bus.subscribe(
    "USER_INPUT_RECEIVED",
    handle_user_input
)

event_bus.subscribe(
    "VISION_UPDATED",
    handle_vision_update
)