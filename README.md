# 🎙️ Aish - AI Voice Assistant

Aish is a desktop AI voice assistant built using Python.  
It listens to your voice, converts speech to text, generates intelligent responses using a local AI model, and speaks the reply back to you.

The assistant runs completely **offline using Ollama**, making it lightweight and private.

---

## 🚀 Features

- 🎤 Speech Recognition (Microphone input)
- 🧠 AI Conversation using Local LLM
- 🔊 Text-to-Speech responses
- 🖥️ Tkinter Desktop UI
- 🌙 Dark Mode Interface
- 🎧 Hands-Free Listening Mode
- ⚡ Runs locally with Ollama (no internet required after setup)

---

## 🧠 Architecture

User Speech  
↓  
Speech Recording (sounddevice)  
↓  
Speech-to-Text (Whisper)  
↓  
AI Response (Ollama + Local LLM)  
↓  
Text-to-Speech (Windows TTS)  
↓  
Tkinter UI Display  

---

## 📂 Project Structure

Aish-Voice-Assistant  
│  
├── ui_app.py        # Main UI application  
├── ai_reply.py      # AI response using Ollama  
├── record_test.py   # Microphone recording  
├── stt_test.py      # Speech-to-text using Whisper  
├── tts.py           # Text-to-speech engine  
├── test_tts.py      # TTS testing script  
├── main.py          # Initial assistant version  
└── README.md  

---

## ⚙️ Requirements

Install Python dependencies:

pip install sounddevice scipy openai-whisper ollama

You must also install **Ollama**.

Download here:  
https://ollama.com/download

---

## 🤖 Install AI Model

After installing Ollama, download the model:

ollama pull qwen2.5:0.5b

Check installed models:

ollama list

---

## ▶️ Run the Assistant

Start Ollama:

ollama serve

Run the assistant:

python ui_app.py

---

## 🖥️ UI Preview

The assistant includes a simple desktop interface:

- 🎤 Talk button to start listening  
- 🌙 Sleep button to pause assistant  
- Conversation window displaying dialogue  

---

## 🔊 Voice Interaction Flow

1. Click **Talk**  
2. Speak to Aish  
3. Speech converts to text  
4. AI generates a response  
5. Aish replies with voice  

---

## 📚 Technologies Used

- Python  
- Tkinter (GUI)  
- Whisper (Speech Recognition)  
- Ollama (Local AI Model)  
- SoundDevice  
- Windows Speech API  

---

## 🧑‍💻 Author

Developed as part of an **AIML project** demonstrating integration of:

- Speech Processing  
- AI Models  
- Desktop UI  
- Local AI deployment  

---

## ⭐ Future Improvements

- Wake word detection ("Hey Aish")  
- Better voice synthesis  
- Multi-language support  
- Memory / conversation history  
- Mobile version  

---

## 📜 License

This project is open source and available for educational use.