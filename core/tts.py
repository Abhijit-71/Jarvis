import pyttsx3

def tts(arg):
  try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 160)
    engine.setProperty("voice", "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_DAVID_11.0")
    engine.say(arg)
    engine.runAndWait()
    engine.stop()
  except KeyboardInterrupt:
    engine.stop()
    