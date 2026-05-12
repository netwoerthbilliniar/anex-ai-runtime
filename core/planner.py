from core.llm import ask_llm


def decide_action(message):

    msg = message.lower()

    # ==========================================
    # 🔥 FAST RULE-BASED DETECTION
    # ==========================================

    browser_keywords = [
        "search",
        "google",
        "youtube",
        "browser",
        "internet",
        "website"
    ]

    file_keywords = [
        "create file",
        "make file",
        "save file",
        "write file",
        "text file"
    ]

    vision_keywords = [
        "screenshot",
        "screen",
        "vision",
        "see this",
        "analyze screen"
    ]

    chart_keywords = [
        "chart",
        "graph",
        "plot"
    ]

    # ==========================================
    # 🌐 BROWSER
    # ==========================================

    for word in browser_keywords:

        if word in msg:
            return "browser"

    # ==========================================
    # 📁 FILE
    # ==========================================

    for word in file_keywords:

        if word in msg:
            return "file"

    # ==========================================
    # 📸 VISION
    # ==========================================

    for word in vision_keywords:

        if word in msg:
            return "vision"

    # ==========================================
    # 📊 CHART
    # ==========================================

    for word in chart_keywords:

        if word in msg:
            return "chart"

    # ==========================================
    # 🧠 LLM FALLBACK
    # ==========================================

    try:

        prompt = f"""
You are an AI tool classifier.

User message:
{message}

Choose ONLY ONE:

- browser
- file
- vision
- chart
- chat

Reply with ONLY one word.
"""

        response = ask_llm(prompt)

        response = response.strip().lower()

        valid = [
            "browser",
            "file",
            "vision",
            "chart",
            "chat"
        ]

        for item in valid:

            if item in response:
                return item

    except Exception as e:

        print("Planner Error:", e)

    # ==========================================
    # ✅ DEFAULT
    # ==========================================

    return "chat"