import sounddevice as sd
import speech_recognition as sr
import numpy as np


SAMPLE_RATE = 16000
CHANNELS = 1
RECORD_SECONDS = 5


def listen():

    print("Listening...")

    try:

        audio_data = sd.rec(
            int(RECORD_SECONDS * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="int16"
        )

        sd.wait()

        print("Processing...")

        audio = sr.AudioData(
            audio_data.tobytes(),
            SAMPLE_RATE,
            2
        )

        recognizer = sr.Recognizer()

        try:

            text = recognizer.recognize_google(
                audio
            )

            print(
                f"You said: {text}"
            )

            return text

        except sr.UnknownValueError:

            print(
                "Sorry, I couldn't understand."
            )

            return ""

        except sr.RequestError as error:

            print(
                f"Speech recognition service error: {error}"
            )

            return ""

    except Exception as error:

        print(
            f"Microphone error: {error}"
        )

        return ""