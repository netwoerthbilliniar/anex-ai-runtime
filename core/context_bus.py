class ContextBus:

    def __init__(self):

        self.state = {
            "last_user_input": None,
            "last_response": None,
            "active_agent": None,
            "active_tasks": [],
            "vision_data": {},
            "conversation_history": [],
            "system_status": "idle"
        }

    def set(self, key, value):

        self.state[key] = value

    def get(self, key):

        return self.state.get(key)

    def append_conversation(self, role, message):

        self.state["conversation_history"].append({
            "role": role,
            "message": message
        })

    def clear_tasks(self):

        self.state["active_tasks"] = []


# Global shared instance
context_bus = ContextBus()