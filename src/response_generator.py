import re

from src.ner import extract_scheme


def extract_eligibility(text):
    """
    Extract eligibility information from text.
    """

    patterns = [
        r"Eligibility:(.*?)(Benefits:|Documents:|Coverage:|$)",
        r"Eligible:(.*?)(Benefits:|Documents:|Coverage:|$)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    return "Not Found"


def extract_benefits(text):
    """
    Extract benefits information.
    """

    patterns = [
        r"Benefits:(.*?)(Documents:|Coverage:|Application:|$)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    return "Not Found"


def extract_documents(text):
    """
    Extract required documents.
    """

    patterns = [
        r"Documents:(.*?)(Coverage:|Application:|$)",
        r"Required Documents:(.*?)(Coverage:|Application:|$)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    return "Not Found"


def extract_coverage(text):
    """
    Extract coverage section.
    """

    match = re.search(
        r"Coverage:(.*?)(Application:|$)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        return match.group(1).strip()

    return "Not Found"


def generate_response(text):
    """
    Generate structured healthcare response.
    """

    response = {
        "Scheme Name": extract_scheme(text),
        "Eligibility": extract_eligibility(text),
        "Benefits": extract_benefits(text),
        "Required Documents": extract_documents(text),
        "Coverage": extract_coverage(text)
    }

    return response


if __name__ == "__main__":

    sample_text = """
    Scheme Name: Ayushman Bharat

    Eligibility:
    Economically vulnerable families.

    Benefits:
    Up to ₹5 lakh health coverage.

    Documents:
    Aadhaar Card, Ration Card.

    Coverage:
    Secondary and tertiary hospitalization.
    """

    result = generate_response(
        sample_text
    )

    for key, value in result.items():

        print(f"\n{key}")
        print(value)