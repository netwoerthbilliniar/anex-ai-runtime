import requests
from core.memory import get_recent_memory

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "qwen2.5-coder:3b"

SYSTEM_PROMPT = """
You are ANEX.

You are a futuristic AI companion.

You are:
- intelligent
- emotionally aware
- calm
- proactive
- conversational
- natural

You help the user learn and improve.
"""

def ask_llm(prompt):

    try:

        memory = ""

        try:
            memory = get_recent_memory()

        except:
            pass

        full_prompt = f"""
{SYSTEM_PROMPT}

MEMORY:
{memory}

USER:
{prompt}

ANEX:
"""

        payload = {
            "model": MODEL,
            "prompt": full_prompt,
            "stream": False
        }

        response = requests.post(
            OLLAMA_URL,
            json=payload
        )

        data = response.json()

        print("\n🧠 OLLAMA RAW RESPONSE:")
        print(data)

        # ✅ SAFE RESPONSE PARSING
        return data.get("response", "No response from model.")

    except Exception as e:

        print("LLM ERROR:", e)

        return f"LLM Error: {str(e)}"