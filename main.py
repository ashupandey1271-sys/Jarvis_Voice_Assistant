from speech_engine import speak, listen
from pc_control import open_website, open_app, get_time, get_date
from brain import ask_ai


def handle_command(command: str) -> bool:
    """Process one command. Returns False if Jarvis should stop."""
    if not command:
        return True

    if "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye!")
        return False

    if "time" in command:
        speak(get_time())
        return True

    if "date" in command:
        speak(get_date())
        return True

    if "open" in command:
        target = command.replace("open", "").strip()
        result = open_website(target) or open_app(target)
        speak(result if result else f"I don't know how to open {target} yet.")
        return True

    # Fallback: send to AI brain
    reply = ask_ai(command)
    speak(reply)
    return True


def main():
    speak("Jarvis is online. How can I help you?")
    running = True
    while running:
        command = listen()
        running = handle_command(command)


if __name__ == "__main__":
    main()
