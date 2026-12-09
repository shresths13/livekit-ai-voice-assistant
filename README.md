# Local AI Voice Assistant

[![Python CI](https://github.com/shresths13/livekit-ai-voice-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/shresths13/livekit-ai-voice-assistant/actions/workflows/ci.yml)

A privacy-focused conversational AI voice assistant
that supports local inference, speech recognition,
speech synthesis, and multi-turn conversational memory.

## Features

- Local LLM inference using Ollama and Qwen 2.5
- Offline speech recognition using OpenAI Whisper
- Native macOS text-to-speech synthesis
- Multi-turn conversational memory
- Inference and interaction latency tracking
- Experimental LiveKit cloud voice backend
- Automated unit tests and continuous integration

## Architecture

```mermaid
flowchart TD
    A[Microphone] --> B[Whisper Speech Recognition]
    B --> C[Conversation Manager]
    C --> D[Ollama / Qwen 2.5]
    D --> C
    C --> E[macOS Speech Synthesis]
    E --> F[Audio Response]
    C --> G[Latency Metrics]
```

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| Local inference | Ollama, Qwen 2.5 1.5B |
| Speech recognition | Whisper, PyTorch |
| Audio capture | SoundDevice, NumPy |
| Speech synthesis | macOS Speech Engine |
| Cloud backend | LiveKit, OpenAI |
| Testing | Pytest |
| CI/CD | GitHub Actions |

## Getting Started

Requires macOS, Homebrew and Python 3.12.

```bash
git clone https://github.com/shresths13/livekit-ai-voice-assistant.git
cd livekit-ai-voice-assistant

brew install python@3.12 ollama ffmpeg portaudio
brew services start ollama
ollama pull qwen2.5:1.5b

python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Run the voice assistant

```bash
python src/local_assistant.py
```

Press Enter to record a five-second voice prompt.
Type quit to exit.

The first run downloads the Whisper model.
Subsequent local interactions require no paid API.

### Run the text-only assistant

```bash
python src/local_llm.py
```

### Run automated tests

```bash
python -m pytest tests -v
```

## Preliminary Performance

Measured during manual development testing on
an Apple Silicon MacBook.

| Metric | Observed Result |
|---|---|
| Text inference, first response | 1.12 s |
| Text inference, second response | 0.56 s |
| Mean of two text inference samples | 0.84 s |
| Example voice interaction | 8.27 s |
| Example longer voice interaction | 16.34 s |
| Local inference API cost | $0 |
| Unit tests passing locally | 9/9 |

These are preliminary observations, not comprehensive
performance benchmarks. Interaction time includes
recording, transcription, inference and speech playback.

## Security and Privacy

- Local mode processes speech and inference on-device.
- API credentials belong in an untracked .env file.
- Conversation history is maintained in memory.
- Automated tests mock external services and audio devices.

## Current Limitations

- Local voice interaction is turn-based.
- Speech synthesis currently requires macOS.
- Recognition accuracy varies with speech and noise.
- Cloud backend requires separate API credentials and billing.
- Cloud backend has not been fully validated.

## Roadmap

- Voice activity detection
- Streaming speech recognition
- Interruptible speech synthesis
- Configurable inference models
- Structured performance benchmarking
- Cross-platform audio support

## Author

Shresth Singh

Computer Science and Statistics & Data Science
University of Massachusetts Amherst
