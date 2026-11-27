import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLib

recognizer = sr.Recognizer()
tts = pyttsx3.init()

def processCMD(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open youtube" in c.lower():
            webbrowser.open("https://youtube.com")
    elif "open discord" in c.lower():
            webbrowser.open("https://discord.com")
    elif "open facebook" in c.lower():
            webbrowser.open("https://facebook.com")    
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLib.music[song]
        webbrowser.ope(link)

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