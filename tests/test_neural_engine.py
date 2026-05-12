from core.neural_engine import neural_engine
from core.context_bus import context_bus


response = neural_engine.process(
    "Can you see anything?"
)

print("\nResponse:")
print(response)

print("\n")


print("Last User Input:")
print(
    context_bus.get("last_user_input")
)

print("\n")


print("Active Agent:")
print(
    context_bus.get("active_agent")
)

print("\n")


print("Last Response:")
print(
    context_bus.get("last_response")
)

print("\n")


print("Conversation History:")
print(
    context_bus.get(
        "conversation_history"
    )
)
