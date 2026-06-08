import re


def extract_profile(query):

    query = query.lower()

    profile = {
        "age": None,
        "gender": None,
        "income": None,
        "employment": None,
        "pregnant": False,
        "disabled": False
    }

    # Age
    age_match = re.search(r"(\d+)", query)

    if age_match:
        profile["age"] = int(
            age_match.group(1)
        )

    # Gender

    if "male" in query:
        profile["gender"] = "male"

    elif "female" in query:
        profile["gender"] = "female"

    # Income

    if "low income" in query:
        profile["income"] = "low"

    elif "middle income" in query:
        profile["income"] = "middle"

    elif "high income" in query:
        profile["income"] = "high"

    # Employment

    if "government employee" in query:
        profile["employment"] = "government"

    elif "unemployed" in query:
        profile["employment"] = "unemployed"

    elif "employed" in query:
        profile["employment"] = "employed"

    # Pregnancy

    if "pregnant" in query:
        profile["pregnant"] = True

    # Disability

    if "disabled" in query:
        profile["disabled"] = True

    return profile