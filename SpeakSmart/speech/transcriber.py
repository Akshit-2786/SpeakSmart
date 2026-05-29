"""Transcription wrapper supporting multiple backends.

Supported backends:
- 'mock' : returns a fixed or companion transcript file
- 'whisper' : OpenAI Whisper (python package)
- 'faster-whisper' : faster-whisper wrapper (if installed)

The implementation lazily loads heavy models on demand.
"""

import os
import time

_whisper_models = {}
_fw_models = {}


def _report(message, progress_callback=None):
    if progress_callback is not None:
        try:
            progress_callback(message)
        except Exception:
            pass


def _load_whisper(model_size='base', progress_callback=None):
    key = model_size
    if key not in _whisper_models:
        _report(f"Loading Whisper model '{model_size}'...", progress_callback)
        try:
            import whisper
        except Exception:
            raise RuntimeError("Whisper is not available. Install the 'whisper' package.")
        _whisper_models[key] = whisper.load_model(model_size)
    return _whisper_models[key]


def _transcribe_with_whisper(path, model_size='base', progress_callback=None):
    model = _load_whisper(model_size=model_size, progress_callback=progress_callback)
    _report(f"Transcribing with Whisper (size={model_size})...", progress_callback)
    start = time.time()
    result = model.transcribe(path)
    elapsed = time.time() - start
    _report(f"Whisper transcription completed in {elapsed:.1f}s.", progress_callback)
    return result.get("text", "")


def _transcribe_with_faster_whisper(path, model_size='base', device='cpu', progress_callback=None):
    try:
        from faster_whisper import WhisperModel
    except Exception:
        raise RuntimeError("faster-whisper not available. Install 'faster-whisper' to use this backend.")

    key = (model_size, device)
    if key not in _fw_models:
        _report(f"Loading faster-whisper model (size={model_size}, device={device})...", progress_callback)
        _fw_models[key] = WhisperModel(model_size, device=device)

    model = _fw_models[key]
    _report(f"Transcribing with faster-whisper (size={model_size}, device={device})...", progress_callback)
    start = time.time()
    segments, info = model.transcribe(path)
    elapsed = time.time() - start
    _report(f"Faster-whisper transcription completed in {elapsed:.1f}s.", progress_callback)
    text = "".join([s.text for s in segments])
    return text


def transcribe_audio(audio_path, backend='whisper', transcript_fallback=None, model_size='base', device='cpu', progress_callback=None):
    """Transcribe `audio_path` using the chosen backend.

    - backend: 'mock' | 'whisper' | 'faster-whisper'
    - transcript_fallback: path to a fallback transcript file used by 'mock' backend
    - progress_callback: optional callable for status updates
    """
    backend = (backend or 'whisper').lower()

    if backend == 'mock':
        _report("Using mock transcription backend.", progress_callback)
        # Try companion transcript file
        if transcript_fallback and os.path.exists(transcript_fallback):
            _report(f"Loading fallback transcript from {transcript_fallback}.", progress_callback)
            with open(transcript_fallback, 'r', encoding='utf-8') as fh:
                return fh.read().strip()
        return ""

    if backend == 'whisper':
        return _transcribe_with_whisper(audio_path, model_size=model_size, progress_callback=progress_callback)

    if backend in ('faster-whisper', 'faster_whisper'):
        return _transcribe_with_faster_whisper(audio_path, model_size=model_size, device=device, progress_callback=progress_callback)

    raise ValueError(f"Unknown backend: {backend}")