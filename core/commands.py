import os
import datetime
import random
import webbrowser
from PIL import ImageGrab
from core.voice import speak
from utils.process import kill_process
import config.settings as settings


def local_commands(cmd):
    cmd = cmd.lower()

    # =====================================
    #      YOUTUBE
    # =====================================
    if "youtube" in cmd:
        if "search" in cmd:
            q = cmd.replace("search", "").replace("youtube", "").strip()
            speak(f"Searching YouTube for {q}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={q}")
        else:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")
        return True

    # =====================================
    #      SCREENSHOT (FIXED - UNLIMITED)
    # =====================================
    if "screenshot" in cmd:
        try:
            os.makedirs("assets/screenshots", exist_ok=True)

            timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            path = os.path.join("assets/screenshots", f"screenshot_{timestamp}.png")

            img = ImageGrab.grab()
            img.save(path)

            speak("Screenshot saved.")
        except Exception as e:
            print("Screenshot Error:", e)
            speak("Failed to take screenshot.")
        return True

    # =====================================
    #      SYSTEM APPS OPEN/CLOSE
    # =====================================

    apps = {
        "notepad": "notepad",
        "calculator": "calc",
        "paint": "mspaint",
        "command prompt": "cmd",
        "chrome": "chrome",
        "excel": "excel",
        "word": "winword",
        "powerpoint": "powerpnt",
        "vs code": "code",
        "camera": "microsoft.windows.camera:"
    }

    for app, exe in apps.items():
        if f"open {app}" in cmd:
            speak(f"Opening {app}.")
            os.system(f"start {exe}")
            return True

        if f"close {app}" in cmd:
            kill_process(exe)
            speak(f"{app.title()} closed.")
            return True

    # =====================================
    #      FOLDERS
    # =====================================

    if "open downloads" in cmd:
        speak("Opening Downloads.")
        os.system("start %USERPROFILE%\\Downloads")
        return True

    if "open documents" in cmd:
        speak("Opening Documents.")
        os.system("start %USERPROFILE%\\Documents")
        return True

    if "open pictures" in cmd:
        speak("Opening Pictures.")
        os.system("start %USERPROFILE%\\Pictures")
        return True

    if "open desktop" in cmd:
        speak("Opening Desktop.")
        os.system("start %USERPROFILE%\\Desktop")
        return True

    # =====================================
    #      GOOGLE SEARCH
    # =====================================

    if "search google" in cmd or ("google" in cmd and "search" in cmd):
        q = cmd.replace("search google", "").replace("google search", "").replace("search", "").strip()
        speak(f"Searching Google for {q}")
        webbrowser.open(f"https://www.google.com/search?q={q}")
        return True

    # =====================================
    #      TIME & DATE
    # =====================================

    if "what time" in cmd or ("time" in cmd and "what" in cmd):
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}.")
        return True

    if "date" in cmd or "today" in cmd:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {today}.")
        return True

    # =====================================
    #      WEATHER (PLACEHOLDER)
    # =====================================

    if "weather" in cmd:
        speak("Weather feature coming soon.")
        return True

    # =====================================
    #      MATH CALCULATION
    # =====================================

    if ("calculate" in cmd or "what is" in cmd) and any(x in cmd for x in ["+", "-", "*", "/", "plus", "minus", "times", "divided"]):
        try:
            expression = (
                cmd.replace("calculate", "")
                .replace("what is", "")
                .replace("plus", "+")
                .replace("minus", "-")
                .replace("times", "*")
                .replace("multiplied by", "*")
                .replace("divided by", "/")
                .strip()
            )
            result = eval(expression)
            speak(f"The answer is {result}.")
        except:
            speak("I couldn't calculate that.")
        return True


    # =====================================
    #      CLEAR HISTORY
    # =====================================

    if "clear history" in cmd or "forget" in cmd:
        settings.conversation_history.clear()
        speak("Conversation history cleared.")
        return True

    # =====================================
    #      SHUTDOWN / LOGOFF
    # =====================================

    if "shutdown" in cmd:
        speak("Shutting down.")
        os.system("shutdown /s /t 1")
        return True

    if "logoff" in cmd:
        speak("Logging off.")
        os.system("shutdown -l")
        return True

    # =====================================
    #      EXIT / STOP LISTENING
    # =====================================

    if any(x in cmd for x in ["exit", "quit", "bye", "stop listening",'goodbye','thanks','nandri','goodnight']):
        speak("Goodbye! See you soon.")
        raise SystemExit

    return False
