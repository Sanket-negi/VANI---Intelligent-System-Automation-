import pyttsx3

def set_female_voice():
    voices = engine.getProperty("voices")

    for voice in voices:
        voice_name = voice.name.lower()
        voice_id = voice.id.lower()
        if (
            "female" in voice_name
            or "zira" in voice_name        # Windows female voice
            or "samantha" in voice_name   # macOS female voice
            or "woman" in voice_name
        ):
            engine.setProperty("voice", voice.id)
            return

    # Fallback: use second voice if exists
    if len(voices) > 1:
        engine.setProperty("voice", voices[1])

# Set female voice once


def speak(text):
    import pyttsx3

    print("🎤 Christine:", text)

    engine = pyttsx3.init()
    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")
    if len(voices) > 1:
        engine.setProperty("voice", voices[1].id)

    engine.say(text)
    engine.runAndWait()
    engine.stop()
