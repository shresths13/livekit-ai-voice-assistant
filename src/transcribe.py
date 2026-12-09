import sounddevice as sd
import whisper


class SpeechRecognizer:
    def __init__(self, model="tiny.en"):
        self.sample_rate = 16000
        self.model = whisper.load_model(model, device="cpu")

    def listen(self, duration=5):
        print(f"Listening for {duration} seconds...")

        audio = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        result = self.model.transcribe(
            audio.flatten(),
            fp16=False,
            language="en"
        )

        return result["text"].strip()


if __name__ == "__main__":
    recognizer = SpeechRecognizer()
    print("Transcription:", recognizer.listen())
