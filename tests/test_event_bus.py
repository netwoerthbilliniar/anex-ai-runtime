from core.event_bus import event_bus


# Listener functions
def on_vision_update(data):

    print("Vision Event Received:")
    print(data)


def on_voice_command(data):

    print("Voice Command Received:")
    print(data)


# Subscribe listeners
event_bus.subscribe(
    "VISION_UPDATED",
    on_vision_update
)

event_bus.subscribe(
    "VOICE_COMMAND",
    on_voice_command
)


# Emit events
event_bus.emit(
    "VISION_UPDATED",
    {"objects": ["person", "monitor"]}
)

print("\n")

event_bus.emit(
    "VOICE_COMMAND",
    {"text": "Hello ANEX"}
)