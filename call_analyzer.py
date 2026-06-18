import speech_recognition as sr
from classifier import classify
import csv

audio_file = "recordings/call1.wav"

r = sr.Recognizer()

with sr.AudioFile(audio_file) as source:
    audio = r.record(source)

text = r.recognize_google(audio)

result = classify(text)

action = "Delete" if result == "Spam" else "Keep"

print("Text:", text)
print("Category:", result)
print("Action:", action)

with open("results.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([audio_file, text, result, action])