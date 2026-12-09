import time

from local_llm import LocalLLM
from transcribe import SpeechRecognizer
from speech import speak


def main():
    print("Initializing local AI voice assistant...")

    assistant = LocalLLM()
    recognizer = SpeechRecognizer()

    print("Assistant ready. No paid API required.")
    speak("Hello. Your local assistant is ready.")

    while True:
        command = input(
            "\nPress Enter to speak or type quit: "
        ).strip().lower()

        if command in {"quit", "exit"}:
            break

        try:
            start = time.perf_counter()
            prompt = recognizer.listen(duration=5)

            if not prompt:
                print("No speech detected.")
                continue

            print(f"You: {prompt}")

            answer, latency = assistant.chat(prompt)

            print(f"Assistant: {answer}")
            print(f"LLM latency: {latency:.2f}s")

            speak(answer)

            total = time.perf_counter() - start
            print(f"Total interaction time: {total:.2f}s")

        except Exception as error:
            print(f"Interaction failed: {error}")

    print("Assistant stopped.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAssistant stopped.")
