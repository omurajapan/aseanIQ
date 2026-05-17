KEYWORDS = {
    "Identification": ["announced", "proposal", "rumor"],
    "Pre-Feasibility": ["study", "feasibility"],
    "Permitting": ["approval", "permit"],
    "Tendering": ["tender", "bid invitation"],
    "Construction": ["groundbreaking", "construction started"],
    "Delivery": ["handover", "completed"]
}


def classify_stage(text: str):
    text = text.lower()

    for stage, keywords in KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return stage

    return "Identification"
