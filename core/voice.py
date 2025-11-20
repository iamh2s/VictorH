# core/voice.py

import time
import threading
import pyttsx3
import speech_recognition as sr
import config.settings as settings

def speak(text):
    global engine
    print(f"Victor 💬: {text}")
    settings.is_speaking = True
    settings.stop_speaking = False

    def _run():
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", 170)
            engine.setProperty("volume", 1.0)

            # female voice
            voices = engine.getProperty("voices")
            preferred_female = ["zira", "female", "heera", "ananya", "zira pro"]

            for v in voices:
                if any(p in v.name.lower() for p in preferred_female):
                    engine.setProperty("voice", v.id)
                    break

            engine.say(text)

            if not settings.stop_speaking:
                engine.runAndWait()

            engine.stop()

        except Exception as e:
            print("TTS Error:", e)

        finally:
            settings.is_speaking = False

    threading.Thread(target=_run, daemon=True).start()


def listen():
    while settings.is_speaking:
        time.sleep(0.1)

    r = sr.Recognizer()
    r.energy_threshold = 4000
    r.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        print("🎤 Listening...")
        try:
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=8, phrase_time_limit=10)
        except:
            return ""

    try:
        text = r.recognize_google(audio, language="en-IN").lower().strip()
        if settings.is_speaking:
            settings.stop_speaking = True
        print("🧠 Heard:", text)
        return text
    except:
        return ""
