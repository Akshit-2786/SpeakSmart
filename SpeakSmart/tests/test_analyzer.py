from nlp.analyzer import analyze_text


def test_analyze_missing_word():
    expected = "The quick brown fox"
    recognized = "The quick fox"
    errors = analyze_text(expected, recognized)
    assert any("Missing or incorrect word: brown" in e for e in errors)


def test_analyze_unexpected_word():
    expected = "Hello world"
    recognized = "Hello amazing world"
    errors = analyze_text(expected, recognized)
    assert any("Unexpected word spoken: amazing" in e for e in errors)
