import streamlit as st

from main_agent import process_query

st.set_page_config(
    page_title="Persona Adaptive Support Agent",
    page_icon="🤖"
)

st.title("🤖 Persona Adaptive Support Agent")

st.write(
    "Ask a support question and receive a persona-adaptive response."
)

user_query = st.text_area(
    "Enter your support question"
)

if st.button("Submit"):

    if user_query.strip():

        result = process_query(user_query)

        if result["escalated"]:

            st.error("Escalated to Human Agent")

            st.write(result["response"])

            st.subheader("Handoff Details")

            st.json(result["handoff"])

        else:

            st.success(
                f"Detected Persona: {result['persona']}"
            )

            st.info(
                f"Confidence: {result['confidence']:.2f}"
            )

            st.subheader("Response")

            st.write(result["response"])