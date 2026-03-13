import speech_recognition as sr
import pyttsx3
from datetime import datetime


def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150) 
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r= sr.Recognizer()
    with sr.Microphone() as source:
        print("???? Speak now...")
        audio=r.listen(source)

        try:
            command=r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print("could not understand.")
        except sr.RequestError as e:
            print(f"API Error: {e}")
    return ""

def respond_to_command(command):
    if "hello" in command:
        speak("hi there, how can i help you?")
    elif "your name" in command:
        speak("i am your python voice assistent.")
    elif "time" in command:
        now=datetime.now().strftime("%H:%M")
        speak(f"the time is {now}")
    elif "exit" in command or "stop" in command:
        speak("goodbye!")
        return False
    else:
        speak("sorry, i didn't understand that.")
    return True

def main():
    speak("voice assistant activated. how can i help you?")
    while True:
        command=get_audio()
        if command and not respond_to_command(command):
            break 

if __name__ =="__main__":
    main()