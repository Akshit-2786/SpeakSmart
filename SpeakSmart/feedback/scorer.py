import numpy as np

def calculate_pronunciation_score(expected_text, errors):

    total_words = len(expected_text.split())

    error_count = len(errors)

    correct_words = max(0, total_words - error_count)

    score = (correct_words / total_words) * 100

    return round(score, 2)


def calculate_fluency_score(mfcc_features):

    mfcc_variation = np.std(mfcc_features)

    fluency_score = max(0, 100 - (mfcc_variation / 2))

    fluency_score = min(100, fluency_score)

    return round(fluency_score, 2)