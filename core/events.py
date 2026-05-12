# ==========================================
# 🧠 SIMPLE EVENT BUS
# ==========================================

events = []

def add_event(event):

    events.append(event)

    print(f"📌 EVENT: {event}")


def get_events():

    return events[-20:]