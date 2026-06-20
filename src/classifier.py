import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def classify_persona(message):

    prompt = f"""
Classify the user's communication style into EXACTLY ONE category.

Technical Expert:
- Uses technical terminology
- Mentions APIs, code, configurations, logs, errors
- Requests detailed technical information
- Asks normal support questions without emotional language

Frustrated User:
- Shows anger, frustration, urgency, dissatisfaction
- Uses words like:
  frustrated
  broken
  urgent
  immediately
  terrible
  angry
  not working
  failed
  useless
- Complains about a problem

Business Executive:
- Focuses on business impact
- Mentions timelines, revenue, operations, customers, ROI
- Wants concise business-focused answers

IMPORTANT RULES:

1. Only classify as Frustrated User if the message clearly expresses frustration, anger, urgency, or dissatisfaction.

2. Neutral support questions should NOT be classified as Frustrated User.

3. If the message is a normal support question without emotional language, classify it as Technical Expert.

4. When uncertain between Technical Expert and Frustrated User, choose Technical Expert.

Return ONLY valid JSON.

Example:

{{
    "persona": "Technical Expert",
    "confidence": 0.95,
    "reasoning": "The user is asking a normal support question without emotional language."
}}

Message:
{message}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    raw_text = response.text.strip()

    try:
        raw_text = raw_text.replace("```json", "")
        raw_text = raw_text.replace("```", "")
        raw_text = raw_text.strip()

        result = json.loads(raw_text)

        return result

    except Exception:

        return {
            "persona": "Technical Expert",
            "confidence": 0.5,
            "reasoning": "Fallback parser used"
        }


if __name__ == "__main__":

    test_messages = [
        "How do I reset my password?",
        "This password reset is terrible and still not working.",
        "Our production API returns 401 Unauthorized.",
        "Our operational uptime is decreasing and we need a timeline."
    ]

    for msg in test_messages:

        print("\n" + "=" * 60)
        print("MESSAGE:", msg)
        print(classify_persona(msg))