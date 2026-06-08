import re


def detect_intent(query):

    query = query.lower()

    # Age detection
    if re.search(r"\d+", query):
        return "recommendation"

    comparison_keywords = [
        "compare",
        "difference",
        "vs",
        "versus"
    ]

    recommendation_keywords = [
        "eligible",
        "eligibility",
        "recommend",
        "suggest",
        "which scheme",
        "my age",
        "i am",
        "pregnant",
        "vaccination",
        "disabled",
        "age",
        "years old",
        "government employee",
        "low income",
        "senior citizen",
        "child"
    ]

    for keyword in comparison_keywords:

        if keyword in query:
            return "comparison"

    for keyword in recommendation_keywords:

        if keyword in query:
            return "recommendation"

    return "information"


if __name__ == "__main__":

    test_queries = [
        "I am 72 years old",
        "72 years old",
        "I am pregnant",
        "Compare PM-JAY and CGHS",
        "Tell me about CGHS"
    ]

    for q in test_queries:

        print(
            q,
            "->",
            detect_intent(q)
        )