import traceback
import time
from datetime import datetime

from core.llm import ask_llm
from core.planner import decide_action
from core.feedback import save_feedback
from core.chroma_memory import (
    save_memory,
    search_memory,
    get_recent_memories
)
from core.reasoning import think_and_answer
from core.personality import get_personality

from tools.browser import search_google
from tools.file import create_file, open_folder
from tools.vision import take_screenshot
from tools.chart import create_chart_from_input
from tools.voice import speak

# ==================================================
# 🌍 GLOBAL STATE
# ==================================================

last_response = ""
conversation_mode = "normal"

# ==================================================
# 🔊 SAFE VOICE
# ==================================================

def safe_speak(text):

    try:

        if not text:
            return

        text = str(text).strip()

        if text == "":
            return

        speak(text)

    except Exception as e:

        print("VOICE ERROR:", e)

# ==================================================
# 🧠 EMOTION DETECTION
# ==================================================

def detect_emotion(message):

    msg = message.lower()

    if any(word in msg for word in [
        "sad",
        "depressed",
        "tired",
        "alone",
        "hurt",
        "cry",
        "broken"
    ]):
        return "sad"

    elif any(word in msg for word in [
        "excited",
        "happy",
        "awesome",
        "great",
        "amazing"
    ]):
        return "happy"

    elif any(word in msg for word in [
        "angry",
        "frustrated",
        "annoyed"
    ]):
        return "angry"

    return "neutral"

# ==================================================
# 🧠 AUTONOMOUS SUGGESTIONS
# ==================================================

def generate_proactive_thoughts(message):

    suggestions = []

    msg = message.lower()

    if "learn" in msg or "study" in msg:

        suggestions.append(
            "I can also help you create a faster learning roadmap."
        )

    if "project" in msg:

        suggestions.append(
            "You may benefit from breaking this project into smaller milestones."
        )

    if "tired" in msg:

        suggestions.append(
            "You seem mentally overloaded. A short break may help your focus."
        )

    return suggestions

# ==================================================
# 🧠 MAIN AGENT
# ==================================================

def run_agent(message):

    global last_response
    global conversation_mode

    try:

        # ==============================================
        # 🧹 INPUT CLEANING
        # ==============================================

        if not message:

            return "Empty message received."

        message = str(message).strip()

        if message == "":

            return "Please say something."

        msg_lower = message.lower()

        print("\n===================================")
        print("🧠 USER MESSAGE:", message)
        print("===================================\n")

        # ==============================================
        # 🧠 FEEDBACK SYSTEM
        # ==============================================

        if any(x in msg_lower for x in [
            "wrong",
            "not correct",
            "bad answer",
            "incorrect"
        ]):

            save_feedback(message, last_response, "bad")

            reply = """
I understand 👍

Thank you for correcting me.
I will use this feedback to improve future responses.
"""

            safe_speak(reply)

            return reply

        if any(x in msg_lower for x in [
            "good",
            "great",
            "correct",
            "nice answer"
        ]):

            save_feedback(message, last_response, "good")

            reply = """
Thanks 😊

Your feedback helps me evolve and become more useful.
"""

            safe_speak(reply)

            return reply

        # ==============================================
        # 🧠 EMOTION DETECTION
        # ==============================================

        emotion = detect_emotion(message)

        print("💭 DETECTED EMOTION:", emotion)

        # ==============================================
        # 🧠 DECISION ENGINE
        # ==============================================

        decision = decide_action(message)

        if not decision:

            decision = "chat"

        decision = decision.strip().lower()

        print("⚡ DECISION:", decision)

        # ==============================================
        # 🌐 BROWSER TOOL
        # ==============================================

        if "browser" in decision:

            result = search_google(message)

        # ==============================================
        # 📁 FILE TOOL
        # ==============================================

        elif "file" in decision:

            if "folder" in msg_lower:

                result = open_folder()

            else:

                filename = f"anex_file_{int(time.time())}.txt"

                result = create_file(
                    filename,
                    f"""
Created by ANEX

Time:
{datetime.now()}

User Request:
{message}
"""
                )

        # ==============================================
        # 📸 VISION TOOL
        # ==============================================

        elif "vision" in decision:

            file = take_screenshot()

            result = f"""
Screenshot captured successfully.

Saved file:
{file}

I can now visually observe your desktop environment.
"""

        # ==============================================
        # 📊 CHART TOOL
        # ==============================================

        elif "chart" in decision:

            result = create_chart_from_input(message)

        # ==============================================
        # 🤖 ADVANCED COGNITIVE AI MODE
        # ==============================================

        else:

            # ==========================================
            # 🧠 MEMORY SEARCH
            # ==========================================

            memory_context = ""

            try:

                memories = search_memory(message)

                print("\n🧠 MEMORY RESULTS:")
                print(memories)

                if memories:

                    memory_context = "\n".join(memories)

            except Exception as mem_error:

                print("MEMORY SEARCH ERROR:", mem_error)

            # ==========================================
            # 🧠 RECENT MEMORIES
            # ==========================================

            try:

                recent_memories = get_recent_memories(5)

                recent_memory_text = "\n".join(recent_memories)

            except:

                recent_memory_text = ""

            # ==========================================
            # 🧠 PERSONALITY SYSTEM
            # ==========================================

            personality = get_personality()

            # ==========================================
            # 🧠 PROACTIVE SUGGESTIONS
            # ==========================================

            suggestions = generate_proactive_thoughts(message)

            suggestion_text = "\n".join(suggestions)

            # ==========================================
            # 🧠 FULL COGNITIVE CONTEXT
            # ==========================================

            full_context = f"""
{personality}

==================================================

CURRENT EMOTIONAL STATE:
{emotion}

==================================================

LONG TERM MEMORIES:
{memory_context}

==================================================

RECENT MEMORIES:
{recent_memory_text}

==================================================

CURRENT USER MESSAGE:
{message}

==================================================

PROACTIVE IDEAS:
{suggestion_text}

==================================================

IMPORTANT BEHAVIOR RULES:

- Think before responding
- Be emotionally intelligent
- Talk naturally
- Behave like a futuristic AI companion
- Understand hidden intent
- Help the user improve
- Give proactive suggestions
- Be conversational
- Avoid robotic responses
- Be warm and intelligent
- Think deeply before answering
"""

            # ==========================================
            # 🧠 THINKING SYSTEM
            # ==========================================

            try:

                result = think_and_answer(
                    full_context,
                    memory_context
                )

            except Exception as think_error:

                print("THINKING ERROR:", think_error)

                result = ask_llm(full_context)

            # ==========================================
            # 💾 SAVE MEMORIES
            # ==========================================

            try:

                save_memory(f"USER: {message}")

                save_memory(f"ANEX: {result}")

            except Exception as save_error:

                print("SAVE MEMORY ERROR:", save_error)

        # ==============================================
        # 🛡️ RESPONSE SAFETY
        # ==============================================

        if not result:

            result = "I could not generate a proper response."

        result = str(result).strip()

        # ==============================================
        # 🔊 VOICE OUTPUT
        # ==============================================

        safe_speak(result)

        # ==============================================
        # 💾 TRACK LAST RESPONSE
        # ==============================================

        last_response = result

        # ==============================================
        # 🖥️ TERMINAL LOG
        # ==============================================

        print("\n🤖 ANEX RESPONSE:\n")
        print(result)

        # ==============================================
        # ✅ FINAL RETURN
        # ==============================================

        return result

    # ==================================================
    # ❌ GLOBAL ERROR HANDLER
    # ==================================================

    except Exception as e:

        traceback.print_exc()

        error_msg = f"""
ANEX encountered an internal issue.

Error:
{str(e)}
"""

        print(error_msg)

        safe_speak(
            "I encountered an internal issue."
        )

        return error_msg