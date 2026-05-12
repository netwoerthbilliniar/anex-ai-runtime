from core.llm import ask_llm


# ==================================================
# 🧠 THINKING ENGINE
# ==================================================

def think_and_answer(message, memories=""):

    try:

        # ==============================================
        # 🧠 STAGE 1 — DEEP THINKING
        # ==============================================

        thinking_prompt = f"""
You are ANEX.

You are an advanced cognitive AI assistant.

Your task is to deeply think before responding.

==================================================

USER MESSAGE:
{message}

==================================================

RELEVANT MEMORIES:
{memories}

==================================================

THINKING PROCESS:

1. Understand the real intent
2. Detect emotional state
3. Analyze hidden goals
4. Think step-by-step
5. Predict what help would be most useful
6. Think like a supportive futuristic AI companion

IMPORTANT:
Do NOT answer yet.

Instead produce INTERNAL THINKING only.
"""

        internal_thoughts = ask_llm(thinking_prompt)

        print("\n🧠 INTERNAL THINKING:\n")
        print(internal_thoughts)

        # ==============================================
        # 🧠 STAGE 2 — RESPONSE GENERATION
        # ==============================================

        response_prompt = f"""
You are ANEX.

Use the following internal reasoning to generate the BEST response.

==================================================

USER MESSAGE:
{message}

==================================================

MEMORIES:
{memories}

==================================================

INTERNAL THOUGHTS:
{internal_thoughts}

==================================================

RESPONSE RULES:

- Talk naturally
- Sound human-like
- Be emotionally intelligent
- Be futuristic but warm
- Give practical help
- Keep response clear
- Avoid robotic tone
- Be engaging
- Help the user grow

Now generate the FINAL response only.
"""

        draft_response = ask_llm(response_prompt)

        print("\n⚡ DRAFT RESPONSE:\n")
        print(draft_response)

        # ==============================================
        # 🧠 STAGE 3 — SELF EVALUATION
        # ==============================================

        evaluation_prompt = f"""
You are ANEX self-evaluation system.

Evaluate this response carefully.

==================================================

RESPONSE:
{draft_response}

==================================================

CHECK:

1. Is it natural?
2. Is it emotionally intelligent?
3. Is it useful?
4. Is it too robotic?
5. Can it be improved?
6. Is it aligned with user's goals?

If improvement is needed:
Rewrite the response better.

Otherwise:
Return the original response.
"""

        final_answer = ask_llm(evaluation_prompt)

        print("\n✅ FINAL RESPONSE:\n")
        print(final_answer)

        # ==============================================
        # 🛡️ SAFETY FALLBACK
        # ==============================================

        if not final_answer:

            return draft_response

        return final_answer

    # ==================================================
    # ❌ ERROR FALLBACK
    # ==================================================

    except Exception as e:

        print("REASONING ERROR:", e)

        # fallback direct answer
        return ask_llm(message)