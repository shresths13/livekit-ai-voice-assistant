import sys
import json
from pathlib import Path
from unittest.mock import patch

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from local_llm import LocalLLM


@patch("local_llm.urllib.request.urlopen")
def test_chat_response(mock_urlopen):
    response = mock_urlopen.return_value.__enter__.return_value
    response.read.return_value = json.dumps({
        "message": {"content": "Hello Shresth"}
    }).encode()

    assistant = LocalLLM()
    answer, latency = assistant.chat("Hello")

    assert answer == "Hello Shresth"
    assert latency >= 0


@patch("local_llm.urllib.request.urlopen")
def test_conversation_memory(mock_urlopen):
    response = mock_urlopen.return_value.__enter__.return_value
    response.read.return_value = json.dumps({
        "message": {"content": "Nice to meet you"}
    }).encode()

    assistant = LocalLLM()
    assistant.chat("My name is Shresth")
    assistant.chat("What is my name?")

    assert len(assistant.messages) == 5
    assert assistant.messages[1]["content"] == "My name is Shresth"

    request = mock_urlopen.call_args.args[0]
    payload = json.loads(request.data)

    assert payload["messages"][1]["content"] == "My name is Shresth"


def test_default_model():
    assistant = LocalLLM()
    assert assistant.model == "qwen2.5:1.5b"
    assert len(assistant.messages) == 1
