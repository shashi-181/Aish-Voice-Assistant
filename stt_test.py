# stt_test.py
import whisper

model = whisper.load_model("tiny")

def speech_to_text(filename="test.wav"):
    result = model.transcribe(
        filename,
        fp16=False,
        task="transcribe"
    )

    text = result["text"].strip()
    language = result.get("language", "unknown")

    print(f"🌐 Detected language: {language}")

    return text