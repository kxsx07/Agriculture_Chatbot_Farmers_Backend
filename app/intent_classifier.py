def classify_intent(query: str) -> str:
    query = query.lower()

    disease_keywords = [
        "disease", "pest", "infection", "canker", "greening",
        "yellow", "leaf", "fungus", "bacteria", "insect",
        "treatment", "control", "symptom", "prevent"
    ]

    scheme_keywords = [
        "scheme", "subsidy", "government", "loan", "insurance",
        "pmksy", "nhm", "rkvk", "rkvy", "fund", "financial",
        "support", "benefit", "assistance"
    ]

    has_disease = any(word in query for word in disease_keywords)
    has_scheme = any(word in query for word in scheme_keywords)

    if has_disease and has_scheme:
        return "hybrid"
    elif has_disease:
        return "disease"
    elif has_scheme:
        return "scheme"
    else:
        # default fallback
        return "disease"
