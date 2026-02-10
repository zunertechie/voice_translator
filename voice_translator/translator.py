import speech_recognition as sr
from googletrans import Translator
import pyttsx3
import time

r = sr.Recognizer()
translator = Translator()
engine = pyttsx3.init()
engine.setProperty('rate', 160)

print("🎧 Auto Language Voice Translator")
print("Speak Kannada or English")
print("Press CTRL + C to stop\n")

while True:
    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source)

        # Auto detect language
        text = r.recognize_google(audio)
        detected = translator.detect(text).lang

        if detected == "kn":
            translated = translator.translate(text, src="kn", dest="en")
            print("\n🗣 Kannada :", text)
            print("📖 English :", translated.text)
            engine.say(translated.text)
            engine.runAndWait()

        elif detected == "en":
            translated = translator.translate(text, src="en", dest="kn")
            print("\n🗣 English :", text)
            print("📖 Kannada :", translated.text)
            engine.say(translated.text)
            engine.runAndWait()

        else:
            print("\n⚠️ Language not supported:", detected)

        print("-" * 40)
        time.sleep(0.5)

    except KeyboardInterrupt:
        print("\n🛑 Translator stopped")
        break
    except Exception as e:
        print("Error:", e)