from src.classifier import classify_persona
from src.rag_pipeline import retrieve
from src.generator import generate_response
from src.escalator import (
    should_escalate,
    generate_handoff
)


def process_query(user_query):

    if should_escalate(user_query):

        return {
            "escalated": True,
            "response": "Your request requires a human support agent.",
            "handoff": generate_handoff(user_query)
        }

    persona_result = classify_persona(user_query)

    persona = persona_result["persona"]
    confidence = persona_result["confidence"]

    context = retrieve(user_query)

    response = generate_response(
        query=user_query,
        persona=persona,
        context=context
    )

    return {
        "escalated": False,
        "persona": persona,
        "confidence": confidence,
        "response": response
    }


if __name__ == "__main__":

    query = input("Enter your question: ")

    result = process_query(query)

    print("\nRESULT\n")
    print(result)