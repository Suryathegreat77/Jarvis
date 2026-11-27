import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLib
import websites

recognizer = sr.Recognizer()
tts = pyttsx3.init()

def processCMD(c):
    if c.lower().startswith("open"):
        site = c.lower().split(" ")[1]
        sitelink = websites.Yoursites[site]
        webbrowser.open(sitelink)
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLib.music[song]
        webbrowser.open(link)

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

                with sr.Microphone() as source:
                    print("Listening....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCMD(command)

        except Exception as e:
            print(f"Error: {e}")