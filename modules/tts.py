import pyttsx3


def speak(text):

    if not text:
        return

    engine = None

    try:

        engine = pyttsx3.init()

        engine.setProperty(
            "rate",
            175
        )

        engine.setProperty(
            "volume",
            1.0
        )

        engine.say(
            str(text)
        )

        engine.runAndWait()

    except Exception as error:

        print(
            "TTS Error:",
            error
        )

    finally:

        if engine is not None:

            try:

                engine.stop()

            except:

                pass

            engine = None 