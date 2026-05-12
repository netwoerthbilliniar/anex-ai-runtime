from tools.vision import take_screenshot

from core.context_bus import context_bus
from core.event_bus import event_bus
from core.logger import logger

# Import event listeners
import core.runtime_events


class NeuralEngine:

    def __init__(self):

        logger.info("Neural Engine Initialized")

    def classify_intent(self, user_input):

        text = user_input.lower()

        if "see" in text or "vision" in text:
            return "vision"

        elif "open" in text or "browser" in text:
            return "browser"

        elif "remember" in text or "memory" in text:
            return "memory"

        else:
            return "general"

    def process(self, user_input):

        logger.info(f"Processing Input: {user_input}")

        # Update shared context
        context_bus.set(
            "last_user_input",
            user_input
        )

        context_bus.append_conversation(
            "user",
            user_input
        )

        # Intent classification
        intent = self.classify_intent(
            user_input
        )

        logger.info(f"Detected Intent: {intent}")

        # Update active agent
        context_bus.set(
            "active_agent",
            intent
        )

        # Emit user input event
        event_bus.emit(
            "USER_INPUT_RECEIVED",
            {
                "text": user_input,
                "intent": intent
            }
        )

        # =========================
        # EXECUTE TOOLS
        # =========================

        if intent == "vision":

            logger.info("Executing Vision Tool")

            screenshot_file = take_screenshot()

            # Emit vision update event
            event_bus.emit(
                "VISION_UPDATED",
                {
                    "screenshot": screenshot_file
                }
            )

            response = (
                f"Screenshot captured: "
                f"{screenshot_file}"
            )

        elif intent == "browser":

            logger.info("Browser tool requested")

            response = (
                "Browser agent not connected yet"
            )

        elif intent == "memory":

            logger.info("Memory tool requested")

            response = (
                "Memory agent not connected yet"
            )

        else:

            logger.info("General processing")

            response = (
                "General response generated"
            )

        # =========================
        # STORE RESPONSE
        # =========================

        context_bus.set(
            "last_response",
            response
        )

        context_bus.append_conversation(
            "assistant",
            response
        )

        logger.info(
            f"Response Generated: {response}"
        )

        return response


# Shared instance
neural_engine = NeuralEngine()