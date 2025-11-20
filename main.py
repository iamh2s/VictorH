# main.py

from core.voice import speak, listen
from core.commands import local_commands
from core.ai import ask_groq

def main():
    speak("Hello, I am Victor, your voice assistant created by Hari. How can I help you today?")

    while True:
        user_text = listen()

        if not user_text:
            continue

        try:
            if local_commands(user_text):
                continue
        except SystemExit:
            break

        reply = ask_groq(user_text)
        speak(reply)

if __name__ == "__main__":
    main()
