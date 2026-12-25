#Q2. Install an external module and use it.
#Answer:
import pyttsx3

engine = pyttsx3.init()

engine.say(input())
engine.runAndWait()