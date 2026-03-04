# main.py
from record_test import record_audio
from stt_test import speech_to_text
from ai_reply import get_ai_reply
from tts import speak

print("🟢 Aish is sleeping... talk to wake her")

awake = False

try:
    while True:
        # 🔴 IMPORTANT: skip silence
        if not record_audio():
            continue

        user_text = speech_to_text().lower()

        if not user_text or len(user_text.strip()) < 2:
            continue

        print("🗣 You said:", user_text)

        # 🟢 SOFT WAKE
        if not awake:
            awake = True
            speak(" Yeah, I’m here.")
            print("🟢 Aish is awake")
            continue

        # 😴 SLEEP COMMAND
        if "sleep" in user_text or "stop listening" in user_text:
            awake = False
            speak("Okay, I’ll be here if you need me.")
            print("😴 Aish is sleeping")
            continue

        # 💬 NORMAL CONVERSATION
        reply = get_ai_reply(user_text)
        print("Aish:", reply)
        speak(reply)

except KeyboardInterrupt:
    print("\n👋 Conversation ended.")