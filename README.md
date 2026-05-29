# SpeakSmart

A Real-Time Speech Feedback System using NLP and Speech Recognition.

[![CI](https://github.com/USERNAME/REPO/actions/workflows/ci.yml/badge.svg)](https://github.com/USERNAME/REPO/actions/workflows/ci.yml)

Replace `USERNAME/REPO` with your GitHub owner and repository to enable the badge.

## Overview
SpeakSmart captures spoken input, converts speech to text, analyzes the text for pronunciation and fluency issues using NLP, and generates corrective suggestions and scores to help users improve spoken communication.

See the academic write-up in `REPORT.md` for full details.

## Features
- Real-time speech capture and transcription
- NLP-based pronunciation and fluency analysis
- Performance scoring and corrective suggestions
- Streamlit frontend for quick demos

## Tech Stack
- Python
- Whisper (or alternative ASR)
- NLTK / spaCy for NLP
- Librosa for audio processing
- Streamlit for UI

## Getting started
1. Create and activate a Python environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the Streamlit demo:

```powershell
streamlit run streamlit_app.py
```

Notes:
- If using Whisper, follow its install instructions; `faster-whisper` is recommended for better demo performance.
- For microphone recording, install `sounddevice`.
- For audio feature extraction, install `librosa`.
- Allow microphone access in your OS when prompted.

## Project structure

- `app.py` — optional Flask/FastAPI backend entrypoint
- `streamlit_app.py` — Streamlit demo app
- `speech/` — audio capture, preprocessing, ASR wrappers
- `nlp/` — NLP analysis code (tokenization, comparisons)
- `feedback/` — scoring and suggestion generation
- `data/samples/` — sample audio and transcripts

## Running tests / examples
- Add sample recordings to `data/samples/` and run the Streamlit app.
- Run the lightweight syntax check and tests locally:

```powershell
python scripts/validate_syntax.py
python scripts/run_tests.py
```

CI: A minimal GitHub Actions workflow is included at `.github/workflows/ci.yml` that runs the same checks on push and pull requests.

## Docker demo
You can run the Streamlit demo in a lightweight Docker container (uses the minimal CI requirements and the sample-audio demo by default):

Build the image:

```powershell
docker build -t speaksmart-demo .
```

Run the container (exposes Streamlit on port 8501):

```powershell
docker run --rm -p 8501:8501 speaksmart-demo
```

Open http://localhost:8501 in your browser. Use the `mock` backend or `Use sample audio` option to demo without large models.


## Report
The full academic-style report is in `REPORT.md`.

## Next steps
- Implement detailed pronunciation scoring and unit tests.
- Add sample dataset download scripts.
