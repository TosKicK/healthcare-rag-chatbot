import re

def recommend_scheme(
    query,
    retriever,
    profile
):

    try:

        recommendations = []

        # Profile-based recommendations

        if profile["income"] == "low":

            recommendations.append({
                "scheme": "Ayushman Bharat PM-JAY",
                "reason": "Low income family detected.",
                "confidence": "95%"
            })

        if profile["employment"] == "government":

            recommendations.append({
                "scheme": "CGHS",
                "reason": "Government employee detected.",
                "confidence": "95%"
            })

        if profile["disabled"]:

            recommendations.append({
                "scheme": "Niramaya",
                "reason": "Disability support scheme.",
                "confidence": "95%"
            })

        # Always retrieve additional schemes

        results = retriever.retrieve(
            query,
            k=3
        )

        existing = {
            rec["scheme"]
            for rec in recommendations
        }

        for result in results:

            scheme_name = (
                result["source"]
                .replace(".txt", "")
                .replace("_", " ")
                .title()
            )

            if scheme_name not in existing:

                recommendations.append({
                    "scheme": scheme_name,
                    "reason": "Retrieved from healthcare knowledge base.",
                    "confidence": "AI Generated"
                })

        return recommendations

    except Exception:

        return [
            {
                "scheme": "National Health Mission",
                "reason": "General healthcare support.",
                "confidence": "70%"
            }
        ]