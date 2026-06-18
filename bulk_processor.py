import os
import csv
import speech_recognition as sr
from classifier import classify

r = sr.Recognizer()

with open("results.csv", "a", newline="") as file:
    writer = csv.writer(file)

    for audio_file in os.listdir("recordings"):

        if audio_file.endswith(".wav"):

            path = os.path.join("recordings", audio_file)

            with sr.AudioFile(path) as source:
                audio = r.record(source)

            text = r.recognize_google(audio)

            category = classify(text)

            action = "Delete" if category == "Spam" else "Keep"

            print(f"\nFile: {audio_file}")
            print(f"Text: {text}")
            print(f"Category: {category}")
            print(f"Action: {action}")

            writer.writerow([audio_file, text, category, action])