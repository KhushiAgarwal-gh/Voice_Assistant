import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes
import os
import time


def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print("You said:", data)
            return data.lower()
        except sr.UnknownValueError:
            print("Sorry, I did not understand")
            return ""


def speechtx(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()


if __name__ == "__main__":

    speechtx("Hello, say hey khushi to start")

    wake_word = sptext()

    if "hey khushi" in wake_word:
        speechtx("Yes, how can I help you")

        while True:
            data1 = sptext()

            if "your name" in data1:
                speechtx("My name is Khushi")

            elif "how old are you" in data1:
                speechtx("I am twenty one years old")

            elif "time" in data1:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                speechtx(f"The time is {current_time}")

            elif "youtube" in data1:
                speechtx("Opening YouTube")
                webbrowser.open("https://www.youtube.com")

            elif "netflix" in data1:
                speechtx("Opening Netflix")
                webbrowser.open("https://www.netflix.com")

            elif "zomato" in data1:
                speechtx("Opening Zomato")
                webbrowser.open("https://www.zomato.com")

            elif "joke" in data1:
                joke = pyjokes.get_joke(language="en", category="neutral")
                speechtx(joke)

            elif "play song" in data1:
                song_path = "C:\\Song"   # change path if needed
                songs = os.listdir(song_path)
                if songs:
                    os.startfile(os.path.join(song_path, songs[0]))

            elif "exit" in data1 or "stop" in data1:
                speechtx("Thank you, goodbye")
                break

            time.sleep(1)

    else:
        print("Fake word not detected")
