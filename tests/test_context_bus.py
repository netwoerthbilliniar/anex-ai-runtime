from core.context_bus import context_bus


# SET values
context_bus.set("last_user_input", "Hello ANEX")

# GET values
print("User Input:")
print(context_bus.get("last_user_input"))

print("\n")


# APPEND conversation
context_bus.append_conversation(
    "user",
    "What can you see?"
)

context_bus.append_conversation(
    "assistant",
    "I can see a monitor."
)

print("Conversation History:")
print(context_bus.get("conversation_history"))

print("\n")


# SYSTEM STATUS
context_bus.set("system_status", "running")

print("System Status:")
print(context_bus.get("system_status"))