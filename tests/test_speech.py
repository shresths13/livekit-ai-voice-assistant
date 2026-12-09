import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from speech import speak


@patch("speech.subprocess.run")
def test_speech_output(mock_run):
    speak("Hello world")
    mock_run.assert_called_once_with(
        ["say", "-r", "185", "--", "Hello world"],
        check=True
    )


@patch("speech.subprocess.run")
def test_empty_input(mock_run):
    speak("")
    mock_run.assert_not_called()


@patch("speech.subprocess.run")
def test_whitespace_input(mock_run):
    speak("   ")
    mock_run.assert_not_called()
