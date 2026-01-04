# 🎓 Automated Lecture Summarizer

A local AI pipeline that converts video lectures into concise, structured Markdown summaries.

This tool automates the entire process: extracting audio from video files, transcribing it using **NVIDIA NeMo (Parakeet TDT)**, and summarizing the content using **Google Gemini**.

## ✨ Features

*   **Batch Processing:** Handles entire folders of `.mp4` video lectures at once.
*   **Smart Audio Handling:** Converts video to MP3, then pre-processes to 16kHz mono WAV for optimal ASR performance.
*   **State-of-the-Art Transcription:** Uses NVIDIA's `parakeet-tdt-0.6b-v3` model for high-speed, high-accuracy transcription.
*   **LLM Summarization:** Leverages Google's Gemini Flash model to generate structured study notes.
*   **Resume Capability:** Skips files that have already been converted or transcribed to save time.

## 🛠️ Prerequisites

Before installing the Python libraries, ensure you have the following system dependencies:

1.  **NVIDIA GPU:** A GPU with CUDA support is **required** for the transcription model.
2.  **FFmpeg:** Required for audio extraction.
    *   **Ubuntu/Debian:** `sudo apt update && sudo apt install ffmpeg`
    *   **macOS:** `brew install ffmpeg`
    *   **Windows:** Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add it to your System PATH.

## 🚀 Installation & Setup

Follow these steps to set up the environment named `transcriber`.

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### 2. Create the Virtual Environment
Create a clean virtual environment specifically named `transcriber`:

```bash
# Linux / macOS
python3 -m venv transcriber

# Windows
python -m venv transcriber
```

### 3. Activate the Environment
You must activate the environment before installing dependencies.

```bash
# Linux / macOS
source transcriber/bin/activate

# Windows (PowerShell)
.\transcriber\Scripts\Activate.ps1

# Windows (Command Prompt)
.\transcriber\Scripts\activate.bat
```

### 4. Install Dependencies
The installation process involves a few specific steps to ensure NVIDIA NeMo and PyTorch utilize your GPU correctly.

**Step A: Install basic requirements**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Step B: Install PyTorch with CUDA support**
Standard PyTorch installations often default to CPU. Force the CUDA 12.6 (or appropriate version for your driver) installation:

```bash
pip uninstall torch torchvision torchaudio -y
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu126
```

> **Note:** NVIDIA NeMo is a heavy library. If you encounter errors regarding `Cython`, ensure it is installed via `pip install Cython` before installing the requirements.

## ⚙️ Configuration

1.  **Get a Google Gemini API Key:**
    *   Visit [Google AI Studio](https://aistudio.google.com/).
    *   Create a free API key.

2.  **Update `config.py`:**
    Open the `config.py` file and paste your API key inside the quotes:
    ```python
    # Gemini Settings
    GOOGLE_API_KEY = "YOUR_PASTED_KEY_HERE"
    ```

3.  **Customize Prompts (Optional):**
    You can modify `prompt_template.txt` to change how the LLM structures the summary (e.g., ask for flashcards instead of bullet points).

## 🏃 Usage

Run the script by pointing it to a folder containing your `.mp4` video files.

```bash
# Ensure your venv is active
source transcriber/bin/activate  # or windows equivalent

# Run the summarizer
python summarize.py "path/to/your/video_folder"
```

### Output
1.  **Transcripts:** Individual `.txt` files containing the raw transcript will be saved next to each video.
2.  **Summaries:** A master file named `Lecture_Summaries.md` will be created in the folder, containing summaries for all processed videos.

## 📂 Project Structure

```text
.
├── config.py            # API keys, paths, and model settings
├── summarize.py         # Main entry point script
├── prompt_template.txt  # Instructions for the LLM
├── requirements.txt     # Python dependencies
├── modules/
│   ├── audio.py         # FFmpeg conversion logic
│   ├── llm.py           # Google Gemini integration
│   ├── transcriber.py   # NVIDIA NeMo / Parakeet pipeline
│   └── utils.py         # Logging and file helpers
└── .gitignore
```

## ⚠️ Troubleshooting

*   **CUDA Errors:** If the script says "CUDA is not available," verify you ran Step 4B of the installation correctly and that `nvidia-smi` works in your terminal.
*   **FFmpeg not found:** Ensure `ffmpeg` can be run from your terminal/command prompt before running the Python script.
*   **NeMo Installation issues:** NeMo requires a C++ compiler. On Linux, install `build-essential`. On Windows, you may need the Visual Studio Build Tools.