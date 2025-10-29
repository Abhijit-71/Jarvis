import queue
import json
from vosk import Model, KaldiRecognizer
import sys
import sounddevice as sd


# Load Vosk model (download and unzip from https://alphacephei.com/vosk/models)
model_path = "" # path to your vosk model folder
model = Model(r"vosk-model-en-us-0.22-lgraph")

# Recognizer (16kHz is standard for Vosk models)
rec = KaldiRecognizer(model, 16000)

# Queue to hold audio data
q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(status, file=sys.stderr)
    q.put(bytes(indata))

# Open microphone stream
def stt():
   with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("🎤 Speak into the microphone...")

    while True:
         data = q.get()
         if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text = result.get("text", "")
            if text:
                print("Recognized:", text)
                return text
            

if __name__ == "__main__":
   while True:
    stt()