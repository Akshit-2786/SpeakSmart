import numpy as np

from feedback.scorer import calculate_pronunciation_score, calculate_fluency_score
from feedback.suggestions import generate_suggestions


def test_pronunciation_score():
    expected = "one two three four"
    errors = ["Missing or incorrect word: two"]
    score = calculate_pronunciation_score(expected, errors)
    assert score == 75.0


def test_fluency_score_perfect():
    mfcc = np.zeros(13)
    score = calculate_fluency_score(mfcc)
    assert score == 100.0


def test_generate_suggestions():
    errors = ["Missing or incorrect word: hello", "Unexpected word spoken: um"]
    suggestions = generate_suggestions(errors)
    assert any("Practice pronunciation of 'hello'" in s for s in suggestions)
    assert any("You may have mispronounced or added 'um'" in s for s in suggestions)
