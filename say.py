from AppKit import NSSpeechSynthesizer  
import objc
import pyttsx3
import sys
import time


def main():
  text = input("What's this? ")
  speak(text)


def speak(text):
  if sys.platform == "darwin":
    speak_macos(text)
  else:
    speak_non_macos(text)


def speak_macos(text):
  # Initialize the speech synthesizer  
  engine = NSSpeechSynthesizer.alloc().init()  
  engine.setVoice_("com.apple.voice.premium.en-US.Zoe")
  # Speak a string  
  engine.startSpeakingString_(text)  
  
  # Wait for speech to finish (optional)  
  while engine.isSpeaking():  
      time.sleep(0.2)  # Prevents the script from exiting prematurely  


def speak_non_macos(text):
  engine = pyttsx3.init()
  engine.say(text)
  engine.runAndWait()


if __name__ == "__main__":
  main()