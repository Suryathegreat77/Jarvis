import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
tts = pyttsx3.init()

def processCMD(c):
    print(c)

def speak(text):
    tts.say(text)
    tts.runAndWait()

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    
    while True:
        r = sr.Recognizer()

        print("Recognizing.....")
        try:
            with sr.Microphone() as source:
                print("Listening.....")
                audio = r.listen(source, timeout = 2, phrase_time_limit = 1)
            command  = r.recognize_google(audio)
            if (command.lower() == "jarvis"):
                speak("Yes Sir")

                with sr.microphone() as source:
                    print("Listening....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCMD(command)

        except Exception as e:
            print(f"Error: {e}")