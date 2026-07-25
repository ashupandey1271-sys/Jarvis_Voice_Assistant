import speech_recognition as sr
import pyttsx3
import config


def speak(text: str):
    """Convert text to speech and play it. Engine is created fresh each call
    to avoid a known pyttsx3 hang bug on Windows when reusing one engine."""
    print(f"Jarvis: {text}")
    engine = pyttsx3.init()
    engine.setProperty('rate', config.VOICE_RATE)
    engine.setProperty('volume', config.VOICE_VOLUME)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def listen() -> str:
    """Listen from microphone and convert speech to text. Returns lowercase text."""
    recognizer = sr.Recognizer()
    try:
        mic = sr.Microphone()
    except OSError as e:
        print(f"Microphone error: {e}")
        speak("I can't access the microphone. Please check your mic connection.")
        return ""

    with mic as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            print("No speech detected, listening again...")
            return ""

    try:
        text = recognizer.recognize_google(audio)
        print(f"You: {text}")
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable right now.")
        return ""
