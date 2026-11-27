# JARVIS Mac — Local-first voice desktop agent

A macOS desktop assistant prototype designed for Apple Silicon.

## Stack
- Python
- PySide6 GUI
- Ollama + Qwen3 local LLM
- whisper.cpp local speech-to-text
- macOS `say` text-to-speech
- SQLite local history

## Flow
Microphone -> speech-to-text -> local LLM -> approved tool -> security policy -> macOS action -> GUI/TTS response.

The LLM is never given an arbitrary shell tool. Computer actions are implemented as explicit Python tools.

## First setup

Recommended: Python 3.12 in a dedicated virtual environment.

Install Ollama and then run:

```bash
ollama pull qwen3:8b
ollama run qwen3:8b
```

Install/build whisper.cpp separately:

```bash
git clone https://github.com/ggml-org/whisper.cpp.git
cd whisper.cpp
cmake -B build
cmake --build build --config Release
sh ./models/download-ggml-model.sh base.en
```

Back in this project:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
python run.py
```

The GUI supports typed commands immediately. The MIC button records a local WAV file and sends it to whisper.cpp for transcription.

## Examples
- Open VS Code
- Open WhatsApp
- Find my Java file
- Find my LoanSaathi project
- Show my system information
- List my Downloads folder
- Create a folder in an approved directory (asks for confirmation)

## WhatsApp
The project includes `open_whatsapp()` and a confirmation-gated `whatsapp_send_file()` interface, but the final GUI automation send step is intentionally not enabled in this starter build. WhatsApp UI automation is brittle because app layouts and accessibility elements can change.

Production workflow:

voice -> identify file/contact -> confirmation -> WhatsApp automation -> verify result

## Privacy
- Ollama is configured to use the local endpoint by default.
- Voice capture is local and saved only as temporary WAV files in `data/audio/`.
- No cloud API is required by this starter project.
- The local agent listens only to registered tools.

Before adding advanced automation, keep the agent behind a local-only API and add confirmations for external communication, file deletion, settings changes, and other sensitive actions.
