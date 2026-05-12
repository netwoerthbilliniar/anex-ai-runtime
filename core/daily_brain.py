from core.memory import load_memory
from core.llm import ask_llm

def summarize_day():

    memories = load_memory()

    text = ""

    for m in memories:
        text += f"""
User: {m['user']}
AI: {m['ai']}
"""

    prompt = f"""
Summarize today's learning and work.

Explain:
- what user learned
- important topics
- weaknesses
- improvements
- future guidance

DATA:
{text}
"""

    return ask_llm(prompt)