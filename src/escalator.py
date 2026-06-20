SENSITIVE_KEYWORDS = [
    "refund",
    "billing",
    "charge",
    "duplicate charge",
    "legal",
    "lawsuit",
    "account modification"
]

def should_escalate(user_query):

    query = user_query.lower()

    for keyword in SENSITIVE_KEYWORDS:
        if keyword in query:
            return True

    return False


def generate_handoff(user_query):

    return {
        "issue": user_query,
        "reason": "Sensitive billing/refund/legal issue",
        "recommended_action": "Human review required"
    }