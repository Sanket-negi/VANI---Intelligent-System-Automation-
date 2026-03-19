import speech_recognition as sr

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Celeste is listening...")
        r.adjust_for_ambient_noise(source,duration=1)
        

        try:
            audio = r.listen(source,timeout=5, phrase_time_limit=5)
            print("Audio Captured")
            text = r.recognize_google(audio)
            print("You:", text)
            return text.lower()
        
        except Exception as e:
            print("VOICE ERROR :", e)
            return ""
