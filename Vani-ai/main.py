from voice_input import listen
from text_to_speech import speak
from brain_gemini import think
from actions import (
    parse_and_send_email,
    parse_and_play_youtube,
    get_weather_today,
    parse_and_send_whatsapp,
    open_gmail,
    open_whatsapp,
    open_github,
    get_current_time,
    google_search,
    parse_google_search
)
from config import ASSISTANT_NAME


# ===============================
# CORE COMMAND PROCESSOR (VERY IMPORTANT FOR UI)
# ===============================

def process_command(command: str):
    command = command.lower()

    if not command:
        return "I did not receive any command."

    # -------- IDENTITY --------
    if "your name" in command or "who are you" in command:
        return f"My name is {ASSISTANT_NAME}. I am your personal AI assistant."

    # -------- TIME --------
    if "time" in command:
        return get_current_time()

    # -------- WEATHER --------
    if "weather" in command:
        return get_weather_today()

    # -------- OPEN GITHUB --------
    if "open" in command and "github" in command:
        open_github()
        return "Opening GitHub."

    # -------- GOOGLE SEARCH --------
    if "search" in command or ("google" in command and "open" not in command):
        query = parse_google_search(command)
        if query:
            google_search(query)
            return f"Searching Google for {query}."
        else:
            return "What would you like me to search for?"

    # -------- OPEN GMAIL --------
    if "open" in command and "gmail" in command:
        open_gmail()
        return "Opening Gmail."

    # -------- EMAIL --------
    if "send" in command and "email" in command:
        if parse_and_send_email(command):
            return "Email sent successfully."
        else:
            return "Please say: send email containing your message to email address."

    # -------- WHATSAPP --------
    if "open whatsapp" in command:
        open_whatsapp()
        return "Opening WhatsApp."

    if "whatsapp" in command and "to" in command:
        if parse_and_send_whatsapp(command):
            return "WhatsApp message sent."
        else:
            return "Please say: send whatsapp message hi to mom."

    # -------- YOUTUBE --------
    if command.startswith("play"):
        if parse_and_play_youtube(command):
            return "Playing on YouTube."
        else:
            return "I could not find the song."

    # -------- FALLBACK AI --------
    return think(command)


# ===============================
# TERMINAL MODE RUNNER
# ===============================

def run_terminal():
    speak(f"Hello. I am {ASSISTANT_NAME}. How can I help you today?")

    while True:
        speak("Select your input mode.")
        mode = input("V = Voice | T = Text: ").lower()

        command = listen() if mode == "v" else input("⌨️ You: ").lower()

        if not command:
            continue

        if "exit" in command or "bye" in command:
            speak("Goodbye. Have a nice day.")
            break

        response = process_command(command)
        speak(response)


# ===============================
# ENTRY POINT
# ===============================

if __name__ == "__main__":
    run_terminal()
