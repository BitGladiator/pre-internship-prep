import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Technical AI Assistant",
    layout="wide"
)


st.title("Technical Documentation Assistant")

st.write(
    "Ask questions about technical documents "
    "or analyze software bug reports."
)



qa_tab, triage_tab = st.tabs([
    "Documentation Q&A",
    "Issue Triage"
])




with qa_tab:

    st.header("Ask a technical question")

    question = st.text_area(
        "Enter your question",
        placeholder="How long is an access token valid?"
    )

    if st.button("Get Answer", key="ask_button"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:
            try:
                with st.spinner("Searching documents..."):

                    response = requests.post(
                        f"{API_URL}/ask",
                        json={"question": question},
                        timeout=120
                    )

                response.raise_for_status()
                result = response.json()

                st.subheader("Answer")
                st.write(result["answer"])

                st.subheader("Sources")

                for source in result.get("sources", []):
                    st.write(
                        f"- {source['source']} "
                        f"(chunk {source['chunk_id']})"
                    )

            except requests.RequestException as error:
                st.error(f"API request failed: {error}")




with triage_tab:

    st.header("Analyze a bug report")

    bug_report = st.text_area(
        "Describe the issue",
        placeholder=(
            "Users cannot log in because their "
            "authentication tokens are rejected."
        )
    )

    if st.button("Analyze Issue", key="triage_button"):

        if len(bug_report.strip()) < 10:
            st.warning(
                "Please enter a bug report with at least 10 characters."
            )

        else:
            try:
                with st.spinner("Analyzing issue..."):

                    response = requests.post(
                        f"{API_URL}/triage",
                        json={"bug_report": bug_report},
                        timeout=120
                    )

                response.raise_for_status()
                result = response.json()

                st.subheader("Triage Result")

                st.write(
                    "**Category:**",
                    result["category"]
                )

                st.write(
                    "**Priority:**",
                    result["priority"]
                )

                st.write(
                    "**Summary:**",
                    result["summary"]
                )

                st.write(
                    "**Suggested Action:**",
                    result["suggested_action"]
                )

                st.json(result)

            except requests.RequestException as error:
                st.error(f"API request failed: {error}")
