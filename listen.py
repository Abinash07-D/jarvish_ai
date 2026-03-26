import speech_recognition as sr
from speak import speak

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language='en-in')
        print("You:", command)
        return command.lower()

    except:
        speak("Please say that again")
        return ""