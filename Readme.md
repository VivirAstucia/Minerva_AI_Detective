## Samurais Innov8_3: Innov8 3.0
# Minerva : AI Detective

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.13+-green.svg)

This project analyzes audio testimonies using OpenAI Whisper for transcription and an LLM (Ollama with gpt-oss:20b or Llama 2) for truth extraction and contradiction detection. It processes multiple audio sessions per subject, transcribes them, and summarizes the most likely truth in JSON format.

### Features
- Batch audio transcription using Whisper
- LLM-based analysis for extracting truth and deception patterns
- Outputs structured JSON and cleaned transcriptions
- Works for all subjects in the audio directory

---

## Setup Instructions

### 1. Install Python & Dependencies

Ensure you have **Python 3.13+** installed.

Install dependencies:
```sh
pip install -r requirements.txt
```

#### Additional requirements
- [ffmpeg](https://ffmpeg.org/download.html) must be installed and **available in your PATH** for Whisper to work.
- Or use `winget install ffmpeg` on Windows.

---

### 2. Install Ollama (for LLMs)

Ollama is used to run open-source LLMs locally.

#### Windows:
1. Download and install Ollama from [https://ollama.com/download](https://ollama.com/download)
2. After installation, open a new terminal and run:
   ```sh
   ollama pull gpt-oss:20b
   ```
   (For a lighter model, use: `ollama pull llama2`)

---

### 3. Usage

Put your audio files in the `data/audio/` folder. Name them like `subject_name_session.mp3` (example: `atlas_2025_1.mp3`).

To run:

```sh
python src/minerva.py
```

What happens:
- Transcribes all audio files and saves them to `transcribed.txt`
- Analyzes testimonies using the LLM (gpt-oss:20b by default, llama2 for lighter option)
- Outputs final analysis to `PrelimsSubmission.json`

---

### 4. Configuration

You can modify settings in `config.py`:
- Change audio directory path
- Switch between whisper models (tiny, base, small, medium, large)
- Change LLM model (gpt-oss:20b, llama2, etc.)
- Add support for more audio formats

### 5. Notes
- Both `ffmpeg` and `ollama` need to be in your PATH
- Processes all subjects automatically
- Supports multiple audio formats: mp3, wav, m4a, flac, aac, ogg, wma
- Run with GPU for much faster processing

---

## References
- [OpenAI Whisper](https://github.com/openai/whisper)
- [Ollama](https://ollama.com/)
- [Llama 2](https://ai.meta.com/llama/)

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Author:** Priyanshu Raj
