import os
import time
import importlib
from pathlib import Path
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
SAMPLE_AUDIO_DIR = APP_DIR / "data" / "samples"

try:
    from speech.recorder import record_audio
    has_recorder = True
except Exception:
    record_audio = None
    has_recorder = False
from speech.transcriber import transcribe_audio

# Use real audio feature extraction if librosa is available, otherwise fallback
if importlib.util.find_spec('librosa'):
    from speech.features import extract_mfcc
else:
    import numpy as _np

    def extract_mfcc(_audio_path):
        # Fallback: return zero MFCC vector when librosa isn't installed
        return _np.zeros(13)

from nlp.analyzer import analyze_text

from feedback.scorer import (
    calculate_pronunciation_score,
    calculate_fluency_score
)

from feedback.suggestions import generate_suggestions


st.title("🎤 SpeakSmart")
st.subheader("Real-Time AI Speech Feedback System")


expected_text = st.text_input(
    "Enter expected sentence:",
    "The cat is on the mat"
)

use_sample = st.checkbox(
    "Use sample audio (no microphone required)",
    value=not has_recorder,
)
if not has_recorder and not use_sample:
    st.warning(
        "Microphone recording is unavailable because `sounddevice` is not installed. "
        "Please enable sample audio or install `sounddevice` to use the microphone."
    )
    use_sample = True

# Detect available ASR backends and GPU
has_whisper = importlib.util.find_spec('whisper') is not None
has_faster_whisper = importlib.util.find_spec('faster_whisper') is not None
has_torch = importlib.util.find_spec('torch') is not None
gpu_available = False
if has_torch:
    try:
        import torch
        gpu_available = torch.cuda.is_available()
    except Exception:
        gpu_available = False

backend_options = ["mock"]
if has_whisper:
    backend_options.append("whisper")
if has_faster_whisper:
    backend_options.append("faster-whisper")

if len(backend_options) == 1:
    st.info("No ASR backends installed; use 'mock' or install 'whisper'/'faster-whisper'.")
else:
    st.write("ASR availability:")
    st.write(f"- whisper installed: {has_whisper}")
    st.write(f"- faster-whisper installed: {has_faster_whisper}")
    st.write(f"- torch installed: {has_torch}; GPU available: {gpu_available}")
    st.write(f"- microphone recorder available: {has_recorder}")

# ASR backend selection (only show available options)
# Prefer faster-whisper if available, then whisper, otherwise mock
default_backend = 'mock'
if 'faster-whisper' in backend_options:
    default_backend = 'faster-whisper'
elif 'whisper' in backend_options:
    default_backend = 'whisper'
default_index = backend_options.index(default_backend) if default_backend in backend_options else 0
asr_backend = st.radio("ASR backend", options=backend_options, index=default_index)

# Model size and device selection when applicable
model_size = 'base'
device = 'cpu'
if asr_backend in ('whisper', 'faster-whisper'):
    model_size = st.selectbox('Model size', options=['tiny', 'base', 'small', 'medium', 'large'], index=1)
    device_options = ['cpu']
    if has_torch and gpu_available:
        device_options.append('cuda')
    device = st.selectbox('Device', options=device_options, index=0)

if st.button("Start Recording / Analyze"):

    progress_area = st.empty()
    progress_messages = []

    def report_progress(message):
        timestamp = time.strftime("%H:%M:%S")
        progress_messages.append(f"**[{timestamp}]** {message}")
        progress_area.markdown("\n".join(progress_messages))

    if use_sample:
        sample_audio_path = SAMPLE_AUDIO_DIR / "input.wav"
        sample_transcript_path = SAMPLE_AUDIO_DIR / "input_transcript.txt"
        st.write(f"Using sample audio: {sample_audio_path}")
        audio_file = str(sample_audio_path)
    else:
        st.write("Recording... Speak now!")
        try:
            audio_file = record_audio()
        except Exception as rec_err:
            st.error(f"Recording failed: {rec_err}")
            # fall back to sample audio so the app remains usable
            sample_audio_path = SAMPLE_AUDIO_DIR / "input.wav"
            sample_transcript_path = SAMPLE_AUDIO_DIR / "input_transcript.txt"
            st.info(f"Falling back to sample audio: {sample_audio_path}")
            audio_file = str(sample_audio_path)
            use_sample = True

    transcript_fallback = str(sample_transcript_path) if use_sample else None

    # Transcription using selected backend
    try:
        with st.spinner(f"Transcribing with {asr_backend}..."):
            recognized_text = transcribe_audio(
                audio_file,
                backend=asr_backend,
                transcript_fallback=transcript_fallback,
                model_size=model_size,
                device=device,
                progress_callback=report_progress,
            )

        if not recognized_text:
            raise RuntimeError("Empty transcription result")
    except Exception as e:
        st.warning(f"ASR backend '{asr_backend}' failed: {e}. Using sample transcript fallback.")
        # load companion transcript if present
        recognized_text = "The cat is on the mat"
        if use_sample:
            transcript_path = SAMPLE_AUDIO_DIR / "input_transcript.txt"
            try:
                with open(transcript_path, "r", encoding="utf-8") as fh:
                    text = fh.read().strip()
                    if text:
                        recognized_text = text
                        st.info(f"Loaded sample transcript from {transcript_path}")
            except Exception:
                pass

    with st.spinner("Extracting audio features..."):
        mfcc_features = extract_mfcc(audio_file)

    errors = analyze_text(expected_text, recognized_text)

    pronunciation_score = calculate_pronunciation_score(expected_text, errors)

    fluency_score = calculate_fluency_score(mfcc_features)

    suggestions = generate_suggestions(errors)

    st.success("Analysis Complete!")

    st.subheader("Recognized Text")
    st.write(recognized_text)

    st.subheader("Detected Errors")

    if errors:
        for error in errors:
            st.write(f"- {error}")
    else:
        st.write("No errors detected!")

    st.subheader("Scores")

    st.write(f"Pronunciation Score: {pronunciation_score}%")

    st.write(f"Fluency Score: {fluency_score}%")

    st.subheader("Suggestions")

    for suggestion in suggestions:
        st.write(f"- {suggestion}")