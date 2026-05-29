def generate_suggestions(errors):

    suggestions = []

    if not errors:

        suggestions.append(
            "Excellent pronunciation and fluency!"
        )

    else:

        for error in errors:

            if "Missing or incorrect word" in error:

                word = error.split(":")[1].strip()

                suggestions.append(
                    f"Practice pronunciation of '{word}'"
                )

            elif "Unexpected word spoken" in error:

                word = error.split(":")[1].strip()

                suggestions.append(
                    f"You may have mispronounced or added '{word}'"
                )

        suggestions.append(
            "Try speaking more slowly and clearly."
        )

    return list(set(suggestions))