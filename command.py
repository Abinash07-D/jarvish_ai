import datetime
import wikipedia
import webbrowser
import os
import pywhatkit
from speak import speak


def execute_command(query):

    if "open youtube" in query:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in query:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "time" in query:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {time}")

    elif "date" in query:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {date}")

    elif "wikipedia" in query:
        speak("Searching Wikipedia")
        query = query.replace("wikipedia", "")
        result = wikipedia.summary(query, sentences=2)
        speak(result)

    elif "play" in query:
        song = query.replace("play", "")
        speak("Playing " + song)
        pywhatkit.playonyt(song)

    elif "open chrome" in query:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "shutdown" in query:
        speak("Shutting down system")
        os.system("shutdown /s /t 5")

    elif "exit" in query or "stop" in query:
        speak("Goodbye")
        return False

    return True