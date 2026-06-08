def compare_schemes(query):

    query = query.lower()

    if (
        ("pm-jay" in query or "ayushman" in query)
        and "cghs" in query
    ):

        return """
# 📊 PM-JAY vs CGHS

| Feature | PM-JAY | CGHS |
|----------|----------|----------|
| Eligibility | Economically vulnerable families | Central Government employees |
| Coverage | ₹5 lakh per family | Comprehensive healthcare services |
| Hospitals | Empanelled public/private hospitals | CGHS network hospitals |
| Cost | Free for beneficiaries | Employee/Pensioner based |
| Beneficiaries | General public | Government employees and pensioners |
"""

    elif (
        "niramaya" in query
        and "cghs" in query
    ):

        return """
# 📊 Niramaya vs CGHS

| Feature | Niramaya | CGHS |
|----------|----------|----------|
| Eligibility | Persons with disabilities | Government employees |
| Coverage | Disability-focused healthcare | General healthcare |
| Beneficiaries | Disabled individuals | Government employees |
"""

    elif (
        "pm-jay" in query
        and "niramaya" in query
    ):

        return """
# 📊 PM-JAY vs Niramaya

| Feature | PM-JAY | Niramaya |
|----------|----------|----------|
| Target Group | Economically weaker families | Persons with disabilities |
| Coverage | ₹5 lakh hospitalization | Specialized disability support |
| Eligibility | Income-based | Disability-based |
"""

    return """
# Comparison Result

Comparison not available for the requested schemes.

Try:
- Compare PM-JAY and CGHS
- Compare Niramaya and CGHS
- Compare PM-JAY and Niramaya
"""