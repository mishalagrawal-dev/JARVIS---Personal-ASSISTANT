from pathlib import Path
import os
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")

WHISPER_CLI = Path(os.getenv("WHISPER_CLI", "../whisper.cpp/build/bin/whisper-cli")).expanduser()
if not WHISPER_CLI.is_absolute():
    WHISPER_CLI = (ROOT / WHISPER_CLI).resolve()

WHISPER_MODEL = Path(os.getenv("WHISPER_MODEL", "../whisper.cpp/models/ggml-base.en.bin")).expanduser()
if not WHISPER_MODEL.is_absolute():
    WHISPER_MODEL = (ROOT / WHISPER_MODEL).resolve()

VOICE_SAMPLE_RATE = int(os.getenv("VOICE_SAMPLE_RATE", "16000"))
VOICE_SECONDS = float(os.getenv("VOICE_SECONDS", "6"))

SAFE_SEARCH_ROOTS = [
    Path(p.strip()).expanduser().resolve()
    for p in os.getenv("SAFE_SEARCH_ROOTS", "~/Desktop,~/Documents,~/Downloads,~/Projects").split(",")
    if p.strip()
]

DATA_DIR = ROOT / "data"
AUDIO_DIR = DATA_DIR / "audio"
DB_PATH = DATA_DIR / "jarvis.db"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
