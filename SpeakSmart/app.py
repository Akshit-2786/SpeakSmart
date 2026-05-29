from speech.recorder import record_audio
from speech.transcriber import transcribe_audio

from nlp.analyzer import analyze_text

from feedback.scorer import (
    calculate_pronunciation_score,
    calculate_fluency_score
)
from feedback.suggestions import generate_suggestions
from speech.features import extract_mfcc

def main():

    expected_text = "The cat is on the mat"

    print("\nExpected Sentence:")
    print(expected_text)

    audio_file = record_audio()

    recognized_text = transcribe_audio(audio_file)
    mfcc_features = extract_mfcc(audio_file)

    print("\nMFCC Features:")
    print(mfcc_features)

    print("\nRecognized Text:")
    print(recognized_text)

    errors = analyze_text(expected_text, recognized_text)

    print("\nDetected Errors:")

    if errors:
        for error in errors:
            print("-", error)
    else:
        print("No errors detected!")

    pronunciation_score = calculate_pronunciation_score(
        expected_text,
        errors
    )

    fluency_score = calculate_fluency_score(
        mfcc_features
    )

    print(f"\nPronunciation Score: {pronunciation_score}%")

    print(f"Fluency Score: {fluency_score}%")

    suggestions = generate_suggestions(errors)

    print("\nSuggestions:")

    for suggestion in suggestions:
        print("-", suggestion)


if __name__ == "__main__":
    main()