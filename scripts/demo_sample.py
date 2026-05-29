import os
import sys

# Ensure project package root is importable
project_root = os.path.abspath('SpeakSmart')
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from speech.transcriber import transcribe_audio
import importlib
import numpy as np
from nlp.analyzer import analyze_text
from feedback.scorer import calculate_pronunciation_score, calculate_fluency_score
from feedback.suggestions import generate_suggestions

# Use real extract_mfcc if librosa is available, otherwise use a fallback
try:
    import librosa  # type: ignore
    from speech.features import extract_mfcc
except Exception:
    def extract_mfcc(_audio_path):
        print('librosa not installed; using synthetic MFCC vector')
        return np.zeros(13)


def main():
    base = os.path.join('SpeakSmart', 'data', 'samples')
    audio_file = os.path.join(base, 'input.wav')
    transcript_file = os.path.join(base, 'input_transcript.txt')

    print('Using sample audio:', audio_file)

    # Try best available ASR backend, fallback to transcript file
    backend = 'mock'
    try:
        import faster_whisper  # type: ignore
        backend = 'faster-whisper'
    except Exception:
        try:
            import whisper  # type: ignore
            backend = 'whisper'
        except Exception:
            backend = 'mock'

    try:
        print('Transcribing with backend:', backend)
        recognized_text = transcribe_audio(audio_file, backend=backend, transcript_fallback=transcript_file)
    except Exception as e:
        print('ASR failed or not installed:', str(e))
        recognized_text = ''
        if os.path.exists(transcript_file):
            with open(transcript_file, 'r', encoding='utf-8') as fh:
                recognized_text = fh.read().strip()
                print('Loaded transcript from', transcript_file)

    if not recognized_text:
        recognized_text = 'The cat is on the mat'
        print('Using default mock transcript.')

    expected_text = 'The cat is on the mat'

    print('\nExpected:', expected_text)
    print('Recognized:', recognized_text)

    try:
        mfcc = extract_mfcc(audio_file)
    except Exception as e:
        print('Audio feature extraction failed or librosa not installed:', str(e))
        mfcc = np.zeros(13)
    print('\nMFCC features (mean):', mfcc)

    errors = analyze_text(expected_text, recognized_text)
    print('\nDetected errors:')
    if errors:
        for e in errors:
            print('-', e)
    else:
        print('No errors detected')

    pscore = calculate_pronunciation_score(expected_text, errors)
    fscore = calculate_fluency_score(mfcc)

    print(f'\nPronunciation score: {pscore}%')
    print(f'Fluency score: {fscore}%')

    suggestions = generate_suggestions(errors)
    print('\nSuggestions:')
    for s in suggestions:
        print('-', s)


if __name__ == '__main__':
    main()
