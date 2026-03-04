# ai_reply.py
import ollama

SYSTEM_PROMPT = """
Your name is Aish.
You are a warm, caring female companion.
You speak casually like a close friend.
Keep replies short, natural, and friendly.
Avoid formal or assistant-like language.
"""

def get_ai_reply(user_text):
    response = ollama.chat(
        model="qwen2.5:0.5b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text}
        ]
    )
    return response["message"]["content"]