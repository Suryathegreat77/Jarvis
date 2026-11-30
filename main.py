import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLib
import websites
from datetime import datetime
import random
import random_replies
import pyjokes
import wikipedia

def speak(text):
    print(f"Jarvis: {text}")
    tts = pyttsx3.init()    
    tts.say(text)
    tts.runAndWait()

def processCMD(c):
    if c.lower().split(" ")[0] == "open":
        words = c.lower().split(" ")
        words.remove("open")
        site = " ".join(words)
        sitelink = websites.Yoursites.get(site)
        if sitelink:
            speak(f"Opening {site}")
            webbrowser.open(sitelink)
        else:
            speak("I don't know that website!")
        return
    
    elif c.lower().split(" ")[0] == "play":
        words = c.lower().split(" ")
        words.remove("play")
        song = " ".join(words)
        songlink = musicLib.music.get(song)
        if songlink:
            speak(f"Playing {song}")
            webbrowser.open(songlink)
        else:
            speak("I couldn't find that song!")
        return
    
    elif "time" in c.lower():
        now = datetime.now()
        current_time = now.strftime("%I:%M %p")
        speak(f"It is {current_time}")
        return
    
    elif "date" in c.lower():
        now = datetime.now()
        date = now.strftime("%A, %d %B")
        speak(f"Today is {date}")
        return
    
    elif "joke" in c.lower():
        speak(pyjokes.get_joke())
        return

    elif c.lower().startswith("search"):
        words = c.lower().split(" ")
        words.remove("search")
        search = "+".join(words)
        speak("searching it up...")
        webbrowser.open("https://www.google.com/search?q=" + search)
        return

    elif c.lower().startswith(("who is", "what is", "tell me about")):
        topic = c.lower()
        topic = topic.replace("who is", "")
        topic = topic.replace("what is", "")
        topic = topic.replace("tell me about", "")
        topic = topic.strip()
        try:
            ans = wikipedia.summary(topic, sentences = 2)
            speak(ans)
        except wikipedia.exceptions.DisambiguationError:
            speak("That could mean a few things. Be more specific!")
        except wikipedia.exceptions.PageError:
            speak("I couldn't find that!")
        return

    for keyword, options in random_replies.replies.items():
        if keyword in c.lower():
            speak(random.choice(options))
            return
    
    speak(random.choice(random_replies.fallback))

if __name__ == "__main__":
    speak("Initializing Jarvis....")

    r = sr.Recognizer()

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)

    while True:
        print("Recognizing.....")
        try:
            with sr.Microphone() as source:
                print("Listening.....")
                audio = r.listen(source, timeout = 5, phrase_time_limit = 3)
            command  = r.recognize_google(audio)
            if "jarvis" in command.lower():
                speak("Yes Sir!")

                with sr.Microphone() as source:
                    print("Listening....")
                    audio = r.listen(source,  timeout = 5)
                    command = r.recognize_google(audio)

                    processCMD(command)

                if "good bye" in command.lower() or "bye" in command.lower() or "exit" in command.lower() or "see you later" in command.lower():
                    break

        except Exception as e:
            print(f"Error: {e}")