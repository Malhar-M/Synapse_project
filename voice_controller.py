import os
import json
import pyaudio
from vosk import Model, KaldiRecognizer
from pynput.keyboard import Key, Controller

# 1. Setup Keyboard
keyboard = Controller()

# 2. Setup Vosk Model (Make sure your folder is named 'model')
if not os.path.exists("model"):
    print("Error: 'model' folder not found!")
    exit(1)

model = Model("model")
rec = KaldiRecognizer(model, 16000)

# 3. Setup Audio
p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, 
                input=True, frames_per_buffer=8000)
stream.start_stream()

print("\n=== VOX CONTROL ACTIVE (M-CHIP OPTIMIZED) ===")
print("Say: JUMP, DOWN, LEFT, RIGHT")

while True:
    data = stream.read(4000, exception_on_overflow=False)
    if rec.AcceptWaveform(data):
        result = json.loads(rec.Result())
        text = result.get("text", "")

        if text:
            print(f"Heard: {text}")

            # Trigger Keys
            if "jump" in text or "up" in text:
                print(">>> KEY: UP")
                keyboard.press(Key.up)
                keyboard.release(Key.up)
            elif "down" in text or "slide" in text or "duck" in text:
                print(">>> KEY: DOWN")
                keyboard.press(Key.down)
                keyboard.release(Key.down)
            elif "left" in text:
                print(">>> KEY: LEFT")
                keyboard.press(Key.left)
                keyboard.release(Key.left)
            elif "right" in text:
                print(">>> KEY: RIGHT")
                keyboard.press(Key.right)
                keyboard.release(Key.right)