
import streamlit as st
from document_reader import extract_text
from quiz_generator import generate_quiz

# Page configuration
st.set_page_config(
    page_title="QuizGen AI",
    page_icon="🧠",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}
.main-title {
    font-size: 42px;
    font-weight: bold;
    color: #7C9CFF;
}
.subtitle {
    color: #AAB2C0;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🧠 QuizGen AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Generate smart quizzes from your study materials using AI.</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
st.sidebar.title("Quiz Settings")

mcq_count = st.sidebar.number_input(
    "MCQ Questions", min_value=0, max_value=30, value=5
)

tf_count = st.sidebar.number_input(
    "True/False Questions", min_value=0, max_value=30, value=3
)

blank_count = st.sidebar.number_input(
    "Fill in the Blanks", min_value=0, max_value=30, value=2
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"]
)

# Upload section
st.subheader("📄 Upload Study Material")

uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf", "docx", "txt", "pptx"]
)

if uploaded_file:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Generate Quiz", type="primary"):

        try:
            with st.spinner("Reading your document..."):
                document_text = extract_text(uploaded_file)

            with st.spinner("Gemini is generating your quiz..."):
                quiz = generate_quiz(
                    document_text,
                    mcq_count,
                    tf_count,
                    blank_count,
                    difficulty
                )

            st.session_state["quiz"] = quiz
            st.session_state["answers"] = {}

            st.success("Your quiz has been generated!")

        except Exception as error:
            st.error(f"Error: {error}")

# Display quiz
if "quiz" in st.session_state:

    st.divider()
    st.header("📝 Your Generated Quiz")

    answers = st.session_state.get("answers", {})

    for i, question in enumerate(st.session_state["quiz"]):

        st.subheader(f"Question {i + 1}")
        st.write(question["question"])

        q_type = question["type"]

        if q_type == "MCQ":
            answers[i] = st.radio(
                "Choose your answer:",
                question["options"],
                key=f"q_{i}",
                index=None
            )

        elif q_type == "True/False":
            answers[i] = st.radio(
                "Choose your answer:",
                question["options"],
                key=f"q_{i}",
                index=None
            )

        elif q_type == "Fill in the Blanks":
            answers[i] = st.text_input(
                "Your answer:",
                key=f"q_{i}"
            )

    st.session_state["answers"] = answers

    if st.button("Submit Quiz", type="primary"):

        score = 0

        for i, question in enumerate(st.session_state["quiz"]):

            user_answer = st.session_state["answers"].get(i)

            if user_answer is not None:
                if user_answer.strip().lower() == question["answer"].strip().lower():
                    score += 1

        total = len(st.session_state["quiz"])

        st.session_state["submitted"] = True
        st.session_state["score"] = score

    # Results
    if st.session_state.get("submitted", False):

        score = st.session_state["score"]
        total = len(st.session_state["quiz"])

        st.divider()
        st.header("🏆 Quiz Results")

        st.metric("Your Score", f"{score}/{total}")

        st.progress(score / total if total else 0)

        for i, question in enumerate(st.session_state["quiz"]):

            user_answer = st.session_state["answers"].get(i)
            correct_answer = question["answer"]

            st.markdown(f"**Question {i + 1}:** {question['question']}")

            if user_answer is not None and user_answer.strip().lower() == correct_answer.strip().lower():
                st.success("Correct!")
            else:
                st.error(f"Incorrect. Correct answer: {correct_answer}")

            st.info(f"Explanation: {question['explanation']}")

