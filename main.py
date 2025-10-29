from core.tts import tts
from core.stt import stt
from ai.model import aibot

while True:
    '''try:'''
    #msg = stt()
    msg = input("enter: ")
    if msg == "quit":
        print("jarvis is going to sleep ...")
        break
    #tts(aibot(msg))
    print(aibot(msg))
    '''except KeyboardInterrupt:
       print("say quit : to stop jarvis")'''