from pathlib import Path
from scipy.io.wavfile import write

DEFAULT_FILENAME = Path(__file__).resolve().parent.parent / "data" / "samples" / "input.wav"

def record_audio(filename=None, duration=5, fs=44100):
    try:
        import sounddevice as sd
    except ImportError as exc:
        raise RuntimeError(
            "Microphone recording requires the `sounddevice` package. "
            "Install it with `pip install sounddevice`."
        ) from exc

    target_file = Path(filename or DEFAULT_FILENAME)
    target_file.parent.mkdir(parents=True, exist_ok=True)

    print("Recording... Speak now!")

    audio = sd.rec(int(duration * fs),
                   samplerate=fs,
                   channels=1,
                   dtype='int16')

    sd.wait()

    write(str(target_file), fs, audio)

    print("Recording saved:", target_file)

    return str(target_file)