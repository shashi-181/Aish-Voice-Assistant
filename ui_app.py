# ui_app.py
import tkinter as tk
import threading
import time

from record_test import record_audio
from stt_test import speech_to_text
from ai_reply import get_ai_reply
from tts import speak

# ---------------- STATE ----------------
awake = False
listening_thread = None

# ---------------- CONTINUOUS LISTEN LOOP ----------------
def listen_loop():
    global awake

    while awake:
        if not record_audio():
            continue

        user_text = speech_to_text()
        if not user_text:
            continue

        chat_box.insert(tk.END, f"You: {user_text}\n")
        chat_box.see(tk.END)

        reply = get_ai_reply(user_text)
        chat_box.insert(tk.END, f"Aish: {reply}\n")
        chat_box.see(tk.END)

        speak(reply)

        time.sleep(0.2)  # small pause for stability


# ---------------- BUTTON ACTIONS ----------------
def start_listening():
    global awake, listening_thread

    if awake:
        return  # already listening

    awake = True
    status_label.config(text="Status: Listening 🎧")
    chat_box.insert(tk.END, "Aish: yeah, I’m here 💛\n")
    chat_box.see(tk.END)
    speak("yeah, I’m here.")

    listening_thread = threading.Thread(
        target=listen_loop,
        daemon=True
    )
    listening_thread.start()


def stop_listening():
    global awake
    awake = False
    status_label.config(text="Status: Sleeping 💤")
    chat_box.insert(tk.END, "Aish: Okay… I’ll rest here 🌙\n")
    chat_box.see(tk.END)
    speak("Okay… I’ll rest here.")


# ---------------- UI ----------------
root = tk.Tk()
root.title("Aish – Voice Companion")
root.geometry("430x540")
root.configure(bg="#121212")

status_label = tk.Label(
    root,
    text="Status: Sleeping 💤",
    font=("Segoe UI", 12),
    fg="#EAEAEA",
    bg="#121212"
)
status_label.pack(pady=10)

chat_box = tk.Text(
    root,
    height=20,
    width=48,
    bg="#1E1E1E",
    fg="#EAEAEA",
    insertbackground="white",
    font=("Segoe UI", 10),
    borderwidth=0
)
chat_box.pack(padx=10, pady=10)

talk_button = tk.Button(
    root,
    text="🎤 Talk (Hands-Free)",
    width=28,
    bg="#2E7DFF",
    fg="white",
    font=("Segoe UI", 11),
    command=start_listening
)
talk_button.pack(pady=6)

sleep_button = tk.Button(
    root,
    text="🌙 Sleep",
    width=28,
    bg="#444444",
    fg="white",
    font=("Segoe UI", 11),
    command=stop_listening
)
sleep_button.pack(pady=6)

root.mainloop()