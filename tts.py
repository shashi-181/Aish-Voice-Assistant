# tts.py
import subprocess
import tempfile
import os

def speak(text):
    if not text.strip():
        return

    # PowerShell command for Windows TTS (female voice)
    ps_command = f'''
    Add-Type -AssemblyName System.Speech
    $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $speak.SelectVoice("Microsoft Zira Desktop")
    $speak.Speak("{text}")
    '''

    subprocess.run(
        ["powershell", "-Command", ps_command],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )