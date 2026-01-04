import os

# --- Paths ---
PROMPT_FILE = "prompt_template.txt"
OUTPUT_MARKDOWN_FILE = "Lecture_Summaries.md"

# --- Audio Settings ---
SAMPLE_RATE = 16000
FFMPEG_QUALITY = "2" # VBR scale 0-9

# --- Model Settings ---
ASR_MODEL_NAME = "nvidia/parakeet-tdt-0.6b-v3"

# Gemini Settings
GOOGLE_API_KEY = ""
LLM_MODEL_NAME = "gemini-3-flash-preview"
