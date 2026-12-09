import sys
from pathlib import Path
from unittest.mock import patch
import numpy as np

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from transcribe import SpeechRecognizer


@patch("transcribe.whisper.load_model")
def test_model_initialization(mock_load):
    recognizer = SpeechRecognizer()

    mock_load.assert_called_once_with(
        "tiny.en", device="cpu"
    )
    assert recognizer.sample_rate == 16000


@patch("transcribe.sd.wait")
@patch("transcribe.sd.rec")
@patch("transcribe.whisper.load_model")
def test_audio_transcription(mock_load, mock_rec, mock_wait):
    mock_rec.return_value = np.zeros(
        (80000, 1), dtype=np.float32
    )

    mock_load.return_value.transcribe.return_value = {
        "text": " Hello world "
    }

    recognizer = SpeechRecognizer()

    assert recognizer.listen(5) == "Hello world"

    mock_rec.assert_called_once_with(
        80000,
        samplerate=16000,
        channels=1,
        dtype="float32"
    )

    mock_wait.assert_called_once()


@patch("transcribe.sd.wait")
@patch("transcribe.sd.rec")
@patch("transcribe.whisper.load_model")
def test_empty_transcription(mock_load, mock_rec, mock_wait):
    mock_rec.return_value = np.zeros(
        (80000, 1), dtype=np.float32
    )

    mock_load.return_value.transcribe.return_value = {
        "text": " "
    }

    recognizer = SpeechRecognizer()
    assert recognizer.listen() == ""
