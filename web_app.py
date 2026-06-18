import streamlit as st
import speech_recognition as sr
from classifier import classify
import tempfile

st.title("Call Classification System")

uploaded_files = st.file_uploader(
    "Upload WAV files",
    type=["wav"],
    accept_multiple_files=True
)

if uploaded_files:
    for uploaded_file in uploaded_files:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_file:
          temp_file.write(uploaded_file.read())
          temp_path = temp_file.name

        r = sr.Recognizer()

        with sr.AudioFile(temp_path) as source:
           audio = r.record(source)

        text = r.recognize_google(audio)

        category = classify(text)

        action = "Delete" if category == "Spam" else "Keep"

        st.write("Text:", text)
        st.write("Category:", category)
        st.write("Action:", action)