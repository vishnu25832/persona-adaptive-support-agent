import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_response(query, persona, context):

    context_text = "\n\n".join(context)

    if persona == "Technical Expert":

        style = """
        Give detailed technical explanations.
        Include troubleshooting steps.
        Use technical terminology.
        """

    elif persona == "Frustrated User":

        style = """
        Be empathetic.
        Use simple language.
        Give clear action steps.
        """

    else:

        style = """
        Be concise.
        Focus on business impact.
        Focus on timelines and outcomes.
        """

    prompt = f"""
    Persona:
    {persona}

    Style:
    {style}

    Context:
    {context_text}

    User Question:
    {query}

    Use only the provided context.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text