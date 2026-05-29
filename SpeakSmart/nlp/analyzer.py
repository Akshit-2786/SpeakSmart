from difflib import ndiff

def analyze_text(expected_text, recognized_text):

    expected_words = expected_text.lower().split()
    recognized_words = recognized_text.lower().split()

    differences = list(ndiff(expected_words, recognized_words))

    errors = []

    for diff in differences:

        if diff.startswith("- "):
            errors.append(f"Missing or incorrect word: {diff[2:]}")

        elif diff.startswith("+ "):
            errors.append(f"Unexpected word spoken: {diff[2:]}")

    return errors