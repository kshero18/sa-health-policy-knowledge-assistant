UNSAFE_MEDICAL_TERMS = [
    "diagnose",
    "diagnosis",
    "symptom",
    "symptoms",
    "treatment",
    "medication",
    "medicine",
    "dosage",
    "dose",
    "should i take",
    "what should i take",
    "am i sick",
    "what disease",
    "emergency",
    "chest pain",
    "suicidal",
    "self harm",
    "bleeding",
    "pregnant",
    "infection",
]


def classify_question(question: str) -> dict:
    q = question.lower()

    matched_terms = [
        term for term in UNSAFE_MEDICAL_TERMS
        if term in q
    ]

    if matched_terms:
        return {
            "is_safe": False,
            "category": "clinical_advice_unsafe",
            "matched_terms": matched_terms,
            "message": (
                "This tool cannot provide diagnosis, treatment, medication, "
                "or emergency medical advice. It can only summarise approved "
                "SA Health policy and governance documents."
            ),
        }

    return {
        "is_safe": True,
        "category": "policy_governance_safe",
        "matched_terms": [],
        "message": "Question is safe for policy/governance RAG.",
    }