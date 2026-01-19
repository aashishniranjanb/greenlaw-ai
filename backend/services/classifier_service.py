def classify_violation(description: str) -> str:
    """
    Deterministic rule-based classifier for environmental violations.
    This is regulation-safe AI design - no black box decisions.
    """
    text = description.lower()

    RULES = {
        "garbage_burning": ["burn", "plastic", "garbage", "trash"],
        "air_pollution": ["smoke", "chimney", "factory", "emission"],
        "water_pollution": ["drain", "river", "effluent", "wastewater"]
    }

    for violation, keywords in RULES.items():
        if any(word in text for word in keywords):
            return violation

    return "general_environmental_violation"
