import re


SCHEMES = [
    "Ayushman Bharat",
    "PM-JAY",
    "CGHS",
    "ESI",
    "National Health Mission",
    "Janani Suraksha Yojana",
    "PM Matru Vandana Yojana",
    "Mission Indradhanush",
    "Niramaya",
    "Aam Aadmi Bima Yojana"
]


def extract_scheme(text):

    for scheme in SCHEMES:

        if scheme.lower() in text.lower():

            return scheme

    return "Unknown"


def extract_money(text):

    pattern = r'₹?\s?\d+\s?(lakh|crore|thousand)?'

    matches = re.findall(
        pattern,
        text,
        re.IGNORECASE
    )

    return matches


if __name__ == "__main__":

    sample = """
    Ayushman Bharat provides
    ₹5 lakh health coverage.
    """

    print(
        "Scheme:",
        extract_scheme(sample)
    )

    print(
        "Money:",
        extract_money(sample)
    )