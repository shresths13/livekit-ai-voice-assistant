import subprocess


def speak(text):
    if text.strip():
        subprocess.run(
            ["say", "-r", "185", "--", text],
            check=True
        )


if __name__ == "__main__":
    speak("Hello Shresth. Your local AI voice assistant is working.")
