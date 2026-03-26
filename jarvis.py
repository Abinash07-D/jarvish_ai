from speak import speak
from listen import take_command
from command import execute_command
import datetime


def wish():
    hour = int(datetime.datetime.now().hour)

    if hour < 12:
        speak("Good Morning")

    elif hour < 18:
        speak("Good Afternoon")

    else:
        speak("Good Evening")

    speak("I am Jarvis. Your desktop assistant")


if __name__ == "__main__":

    wish()

    running = True

    while running:
        query = take_command()

        if query:
            running = execute_command(query)