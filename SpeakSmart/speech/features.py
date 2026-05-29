import numpy as np

def extract_mfcc(audio_path):
    try:
        import librosa
    except ImportError as exc:
        raise RuntimeError(
            "Audio feature extraction requires `librosa`. "
            "Install it with `pip install librosa`."
        ) from exc

    audio, sample_rate = librosa.load(audio_path)

    mfccs = librosa.feature.mfcc(
        y=audio,
        sr=sample_rate,
        n_mfcc=13
    )

    mfccs_mean = np.mean(mfccs.T, axis=0)

    return mfccs_mean