# Jarvis
A voice assistant I made in Python. You say "Jarvis", it says "Yes Sir!", and then you tell it what to do.

## What it can do
- open websites
- Play songs from my own list
- Tell the time and date
- Tell programming jokes
- search things
- Read Wikipedia summaries
- chat back with some predefined replies
- Say it didn't understand if I say something random and is not present in the code
- Quit when I say "bye"

## How it works
1. It listens through the mic for the wake word "Jarvis"
2. then it listens once more for the command.
3. Google's speech recognition turns voice into text (so you need internet).
4. My `processCMD` function checks the text with `if/elif` and runs the right thing
5. `pyttsx3` makes it talk back.

- There is no ChatGPT or any AI model inside it. It only knows what I wrote, plus Wikipedia, so it can't give answer to every question.

## Files
- `main.py`: the main code file
- `websites.py`: my dictionary of websites
- `musicLib.py`: my dictionary of songs
- `random_replies.py`: the replies for chatting
- `text_mode.py`: text mode for jarvis

## How to run it
1. Install Python 3
2. Install the libraries:
    ```
    pip install SpeechRecognition pyttsx3 pyaudio pyjokes wikipedia
    ```
    OR
    ```
    pip install -r requirements.txt
    ```
   
3. add your own songs in musicLib.py like this (lowercase names):
   ```python

    music = {
    "song name": "https://youtube.com/..."
    }
   
   ```
4. Run main.py and then wait for "Initializing Jarvis" and say "jarvis"

## Two ways to run it
- Voice mode (needs a mic): `python main.py`
- Text mode (type your commands): `python text_mode.py`

## Problems I know about
- Wikipedia reads 10 sentences and i can't interrupt it!! (Ctrl + C stops it)
- Speech recognition sometimes hears words wrong...
- It needs internet for speech recognition

## What I want to add next
- memory that saves between runs
-  Weather
- Keep listening without saying "Jarvis" every time