# record_test.py
import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np

FS = 16000
SECONDS = 4   # sweet spot for speed + comfort

def record_audio(filename="test.wav"):
    print("🎙 Speak now...")
    audio = sd.rec(
        int(SECONDS * FS),
        samplerate=FS,
        channels=1,
        dtype="float32"
    )
    sd.wait()

    # 🔴 skip silence (MAJOR speed boost)
    if np.max(np.abs(audio)) < 0.01:
        print("🔇 Silence detected, skipping")
        return False

    # normalize audio
    audio = audio / max(0.01, np.max(np.abs(audio)))

    write(filename, FS, audio)
    print("✅ Audio saved as", filename)
    return True