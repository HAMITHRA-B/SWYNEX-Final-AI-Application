
import streamlit as st

from recommender import recommend_resources
from ai_assistant import generate_answer
from evaluator import evaluate_answer


st.set_page_config(
    page_title="AI Smart Study Companion",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Smart Study Companion")

st.write(
    "Your AI-powered learning companion for "
    "finding study resources, understanding topics, "
    "and evaluating answers."
)

st.divider()

tab1, tab2, tab3 = st.tabs([
    "📖 Resource Recommender",
    "🤖 AI Study Assistant",
    "📝 Answer Evaluator"
])


# -------------------------------
# TAB 1: RESOURCE RECOMMENDER
# -------------------------------

with tab1:

    st.header("Study Resource Recommender")

    topic = st.text_input(
        "Enter a subject or topic",
        placeholder="Example: Machine Learning Regression"
    )

    if st.button("Find Study Resources"):

        if not topic.strip():
            st.warning("Please enter a topic.")

        else:
            try:
                results = recommend_resources(topic)

                st.subheader("Recommended Resources")

                if results is None or len(results) == 0:
                    st.info("No matching resources found.")
                else:
                    st.write(results)

            except Exception as e:
                st.error(f"Recommendation error: {e}")


# -------------------------------
# TAB 2: AI STUDY ASSISTANT
# -------------------------------

with tab2:

    st.header("AI Study Assistant")

    question = st.text_area(
        "Enter your question",
        placeholder="Example: Explain Machine Learning."
    )

    level = st.selectbox(
        "Select learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    answer_style = st.selectbox(
        "Select answer style",
        [
            "Step-by-step",
            "Short explanation",
            "Point-wise",
            "Detailed explanation"
        ]
    )

    if st.button("Generate AI Answer"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:
            try:
                with st.spinner("Generating your answer..."):

                    answer = generate_answer(
                        question,
                        level=level,
                        answer_style=answer_style
                    )

                st.subheader("AI Generated Answer")
                st.write(answer)

            except Exception as e:
                st.error(f"AI Assistant error: {e}")



# -------------------------------
# TAB 3: ANSWER EVALUATOR
# -------------------------------

with tab3:

    st.header("Intelligent Answer Evaluator")

    question = st.text_input(
        "Enter the question",
        placeholder="Example: What is Machine Learning?"
    )

    reference_answer = st.text_area(
        "Enter the reference answer",
        placeholder="Enter the expected answer..."
    )

    student_answer = st.text_area(
        "Enter the student's answer",
        placeholder="Enter your answer..."
    )

    if st.button("Evaluate Answer"):

        if not question.strip():
            st.warning("Please enter the question.")

        elif not reference_answer.strip():
            st.warning("Please enter the reference answer.")

        elif not student_answer.strip():
            st.warning("Please enter your answer.")

        else:
            try:
                result = evaluate_answer(
                    question,
                    reference_answer,
                    student_answer
                )

                st.subheader("Evaluation Results")

                st.metric(
                    "Similarity Score",
                    f"{result['score']}%"
                )

                st.write("**Status:**", result["status"])

                st.info(result["feedback"])

            except Exception as e:
                st.error(f"Evaluation error: {e}")
