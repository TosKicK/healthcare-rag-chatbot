from deep_translator import GoogleTranslator


def translate_to_english(text):

    try:

        translated = GoogleTranslator(
            source="auto",
            target="en"
        ).translate(text)

        return translated

    except Exception:

        return text


if __name__ == "__main__":

    text = "मैं 72 साल का हूँ"

    print(
        translate_to_english(text)
    )