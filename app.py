
import streamlit as st
from document_reader import extract_text
from quiz_generator import generate_quiz
import json
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Page configuration
st.set_page_config(
    page_title="QuizGen AI",
    page_icon="🧠",
    layout="wide"
)

# Custom styling

st.markdown("""
<style>

/* Animated background */
.stApp {
    background: linear-gradient(
        -45deg,
        #f8fbff,
        #eaf3ff,
        #f4f7ff,
        #ffffff
    );
    background-size: 400% 400%;
    animation: backgroundFlow 15s ease infinite;
    color: #172b4d;
}

@keyframes backgroundFlow {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Main title animation */
.main-title {
    font-size: 46px;
    font-weight: 800;
    background: linear-gradient(
        90deg,
        #174ea6,
        #3985ff,
        #7659e8,
        #174ea6
    );
    background-size: 300% auto;
    color: transparent;
    background-clip: text;
    -webkit-background-clip: text;
    animation: titleGlow 5s linear infinite,
               fadeIn 1s ease both;
}

@keyframes titleGlow {
    to { background-position: 300% center; }
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Subtitle */
.subtitle {
    color: #526783;
    font-size: 18px;
    animation: fadeIn 1.2s ease both;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    border-radius: 12px;
    border: 1px solid #b8d2ff;
    background: linear-gradient(120deg, #2563eb, #694de6);
    color: white;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    transform: translateY(-4px) scale(1.02);
    box-shadow: 0 10px 25px rgba(37, 99, 235, 0.25);
}

/* File uploader */
section[data-testid="stFileUploader"] {
    border-radius: 16px;
    transition: all 0.35s ease;
}

section[data-testid="stFileUploader"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(37, 99, 235, 0.15);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #eaf2ff,
        #f8fbff
    );
}

/* Smooth transitions */
.stRadio, .stSelectbox, .stNumberInput {
    transition: all 0.3s ease;
}

/* Respect reduced-motion preferences */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

/* ===== FIX TEXT VISIBILITY ===== */

.stApp,
.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #19345c !important;
}

/* Sidebar text */

/* Number input */
.stNumberInput input {
    background: #ffffff !important;
    color: #19345c !important;
    border: 1px solid #b8d2ff !important;
}

/* Number input buttons */
.stNumberInput button {
    background: #2563eb !important;
    color: #ffffff !important;
}

.stNumberInput button svg {
    fill: #ffffff !important;
    color: #ffffff !important;
}

/* Difficulty dropdown */
.stSelectbox div[data-baseweb="select"] {
    background: #ffffff !important;
    color: #19345c !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #19345c !important;
}

/* Upload area */
section[data-testid="stFileUploader"] {
    background: #ffffff !important;
    border: 2px dashed #6b9cff !important;
}

/* Upload button and its text */
section[data-testid="stFileUploader"] button {
    background: #2563eb !important;
    color: white !important;
}

section[data-testid="stFileUploader"] button * {
    color: white !important;
}

/* Upload instructions */
section[data-testid="stFileUploader"] small,
section[data-testid="stFileUploader"] span {
    color: #19345c !important;
}

/* Smooth input hover effects */
.stNumberInput,
.stSelectbox {
    transition: all 0.3s ease;
}

.stNumberInput:hover,
.stSelectbox:hover {
    transform: translateY(-2px);
}


/* Input fields */
.stNumberInput input,
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #ffffff !important;
    color: #19345c !important;
    border-radius: 10px !important;
}

/* File uploader */
section[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.85) !important;
    border: 2px dashed #76a5f5 !important;
    border-radius: 18px !important;
    padding: 12px !important;
}

section[data-testid="stFileUploader"] * {
    color: #19345c !important;
}

/* Uploader button */
section[data-testid="stFileUploader"] button {
    background: #2563eb !important;
    color: white !important;
    border-radius: 10px !important;
}

/* Sidebar background */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #e1edff,
        #ffffff,
        #edf4ff
    ) !important;
}

/* Better headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    font-weight: 750 !important;
}

/* Smooth card hover */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 16px;
    transition: transform 0.3s ease,
                box-shadow 0.3s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 25px rgba(37,99,235,0.12);
}


/* ===== DOCUMENT UPLOADER FIX ===== */

div[data-testid="stFileUploaderDropzone"] {
    background: linear-gradient(
        135deg,
        #ffffff,
        #edf4ff
    ) !important;
    border: 2px dashed #548cff !important;
    border-radius: 18px !important;
}

/* Upload button */
div[data-testid="stFileUploaderDropzone"] button {
    background: linear-gradient(
        120deg,
        #2563eb,
        #694de6
    ) !important;
    border: none !important;
    border-radius: 10px !important;
}

div[data-testid="stFileUploaderDropzone"] button,
div[data-testid="stFileUploaderDropzone"] button * {
    color: #ffffff !important;
}

/* Upload instructions */
div[data-testid="stFileUploaderDropzone"] span,
div[data-testid="stFileUploaderDropzone"] small {
    color: #19345c !important;
}

/* Upload hover animation */
div[data-testid="stFileUploaderDropzone"] {
    transition: all 0.35s ease !important;
}

div[data-testid="stFileUploaderDropzone"]:hover {
    border-color: #2563eb !important;
    box-shadow: 0 8px 25px rgba(37, 99, 235, 0.16);
    transform: translateY(-3px);
}

/* ===== ANIMATED HERO SECTION ===== */

.hero-box {
    position: relative;
    overflow: hidden;
    padding: 55px 35px;
    margin: 25px 0;
    border-radius: 28px;
    background: linear-gradient(
        125deg,
        #102b65,
        #315ee8,
        #7049d8
    );
    background-size: 200% 200%;
    animation: heroGradient 8s ease infinite;
    box-shadow: 0 20px 50px rgba(49, 94, 232, 0.22);
    color: white !important;
}

@keyframes heroGradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.hero-box h2 {
    color: white !important;
    font-size: 38px;
    font-weight: 800;
    animation: heroReveal 1s ease both;
}

.hero-box p {
    color: #e1eaff !important;
    font-size: 17px;
}

.hero-badge {
    display: inline-block;
    padding: 8px 15px;
    border: 1px solid rgba(255,255,255,0.4);
    border-radius: 30px;
    background: rgba(255,255,255,0.13);
    color: white;
    font-size: 13px;
    animation: floatBadge 3s ease-in-out infinite;
}

.hero-orb {
    position: absolute;
    width: 180px;
    height: 180px;
    right: 12%;
    top: 20%;
    border-radius: 50%;
    background: radial-gradient(
        circle at 35% 35%,
        #ffffff,
        #92baff 25%,
        #7864ef 60%,
        transparent 75%
    );
    filter: blur(2px);
    opacity: 0.75;
    animation: orbFloat 5s ease-in-out infinite;
}

.hero-orb-two {
    position: absolute;
    width: 90px;
    height: 90px;
    right: 30%;
    bottom: 12%;
    border-radius: 50%;
    background: radial-gradient(
        circle,
        #ffffff,
        #70d5ff,
        #5468e8
    );
    opacity: 0.7;
    animation: orbFloat 4s ease-in-out infinite reverse;
}

.hero-features {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 25px;
}

.hero-feature {
    padding: 10px 15px;
    border-radius: 12px;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.2);
    color: white;
    font-size: 13px;
    transition: 0.3s ease;
}

.hero-feature:hover {
    transform: translateY(-5px);
    background: rgba(255,255,255,0.28);
}

@keyframes orbFloat {
    0%, 100% {
        transform: translateY(0) rotate(0deg);
    }
    50% {
        transform: translateY(-25px) rotate(12deg);
    }
}

@keyframes floatBadge {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-6px); }
}

@keyframes heroReveal {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (prefers-reduced-motion: reduce) {
    .hero-box, .hero-orb, .hero-orb-two,
    .hero-badge, .hero-box h2 {
        animation: none !important;
    }
}


/* ===== ANIMATED FEATURE CARDS ===== */

.feature-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin: 30px 0;
}

.feature-card {
    padding: 24px 16px;
    border-radius: 18px;
    background: rgba(255,255,255,0.85);
    border: 1px solid #d8e6ff;
    box-shadow: 0 8px 25px rgba(30,70,150,0.07);
    transition: transform 0.35s ease,
                box-shadow 0.35s ease;
    animation: cardAppear 0.8s ease both;
}

.feature-card:nth-child(2) {
    animation-delay: 0.15s;
}

.feature-card:nth-child(3) {
    animation-delay: 0.3s;
}

.feature-card:nth-child(4) {
    animation-delay: 0.45s;
}

.feature-card:hover {
    transform: translateY(-10px) scale(1.02);
    box-shadow: 0 18px 35px rgba(37,99,235,0.16);
    border-color: #8bb4ff;
}

.feature-icon {
    font-size: 32px;
    margin-bottom: 12px;
}

.feature-card h3 {
    font-size: 17px;
    color: #19345c !important;
    margin-bottom: 8px;
}

.feature-card p {
    font-size: 13px;
    color: #64748b !important;
    line-height: 1.6;
}

@keyframes cardAppear {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 850px) {
    .feature-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 500px) {
    .feature-grid {
        grid-template-columns: 1fr;
    }
}


/* ===== INTERACTIVE UPLOAD EXPERIENCE ===== */

div[data-testid="stFileUploaderDropzone"] {
    border: 2px dashed #6b91f5 !important;
    border-radius: 20px !important;
    background: linear-gradient(
        135deg,
        #ffffff,
        #edf4ff
    ) !important;
    transition: all 0.4s ease !important;
}

div[data-testid="stFileUploaderDropzone"]:hover {
    transform: translateY(-5px);
    border-color: #604de8 !important;
    box-shadow: 0 12px 30px rgba(74, 100, 230, 0.18);
}

.upload-status {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 20px;
    margin: 18px 0;
    border-radius: 16px;
    background: linear-gradient(
        120deg,
        #e8f1ff,
        #f5f0ff
    );
    border: 1px solid #c9d9ff;
    animation: uploadAppear 0.7s ease both;
}

.upload-icon {
    font-size: 38px;
    animation: uploadFloat 2.5s ease-in-out infinite;
}

.upload-status h3 {
    color: #19345c !important;
    margin: 0;
}

.upload-status p {
    color: #526783 !important;
    margin: 5px 0 0;
    overflow-wrap: anywhere;
}

@keyframes uploadAppear {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes uploadFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-7px); }
}


/* ===== QUIZ INTERFACE ANIMATIONS ===== */

.quiz-title {
    font-size: 30px;
    font-weight: 800;
    color: #2457c5;
    margin: 25px 0;
}

[class*="st-key-quiz_question_"] {
    background: linear-gradient(135deg, #ffffff, #f0f5ff);
    border: 1px solid #d7e4ff;
    border-radius: 18px;
    padding: 22px;
    margin: 18px 0;
    box-shadow: 0 6px 20px rgba(40, 80, 160, 0.07);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    animation: quizCardEnter 0.65s ease both;
}

[class*="st-key-quiz_question_"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 28px rgba(40, 80, 160, 0.13);
}

.quiz-progress-label {
    color: #2457c5;
    font-weight: 700;
    margin-bottom: 8px;
}

.result-card {
    padding: 28px;
    margin: 20px 0;
    text-align: center;
    border-radius: 22px;
    background: linear-gradient(120deg, #e7efff, #f0eaff);
    border: 1px solid #cbdcff;
    animation: quizCardEnter 0.7s ease both;
}

.result-card h2 {
    color: #2457c5 !important;
    font-size: 30px;
}

@keyframes quizCardEnter {
    from {
        opacity: 0;
        transform: translateY(22px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (prefers-reduced-motion: reduce) {
    [class*="st-key-quiz_question_"],
    .result-card {
        animation: none !important;
        transition: none !important;
    }
}


/* ===== ANIMATED RESULTS DASHBOARD ===== */

.results-dashboard {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin: 25px 0;
}

.result-stat {
    padding: 22px;
    border-radius: 18px;
    text-align: center;
    background: white;
    border: 1px solid #dbe6ff;
    box-shadow: 0 8px 24px rgba(30,70,150,0.07);
    animation: resultAppear 0.7s ease both;
    transition: transform 0.3s ease;
}

.result-stat:hover {
    transform: translateY(-7px);
}

.result-stat h2 {
    font-size: 30px;
    margin: 8px 0;
}

.result-stat p {
    color: #526783 !important;
    margin: 0;
}

.score-ring {
    width: 190px;
    height: 190px;
    margin: 25px auto;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    background: conic-gradient(
        #4f6ff5 0%,
        #8756e8 var(--score),
        #e4eaf5 var(--score),
        #e4eaf5 100%
    );
    animation: scoreReveal 1.4s ease both;
    box-shadow: 0 12px 35px rgba(79,111,245,0.2);
}

.score-inner {
    width: 150px;
    height: 150px;
    border-radius: 50%;
    background: white;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.score-inner h2 {
    color: #315ee8 !important;
    font-size: 36px;
    margin: 0;
}

.score-inner p {
    color: #64748b !important;
    margin: 0;
}

@keyframes scoreReveal {
    from {
        opacity: 0;
        transform: scale(0.65) rotate(-30deg);
    }
    to {
        opacity: 1;
        transform: scale(1) rotate(0);
    }
}

@keyframes resultAppear {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 650px) {
    .results-dashboard {
        grid-template-columns: 1fr;
    }
}

@media (prefers-reduced-motion: reduce) {
    .score-ring, .result-stat {
        animation: none !important;
        transition: none !important;
    }
}


/* ===== PREMIUM ANIMATED APP BACKGROUND ===== */

div[data-testid="stAppViewContainer"] {
    background: linear-gradient(
        -45deg,
        #f0f5ff,
        #e8efff,
        #f4edff,
        #edf7ff
    ) !important;
    background-size: 400% 400% !important;
    animation: backgroundFlow 18s ease infinite;
}

@keyframes backgroundFlow {
    0% {
        background-position: 0% 50%;
    }
    50% {
        background-position: 100% 50%;
    }
    100% {
        background-position: 0% 50%;
    }
}

/* Smooth transitions for buttons */
.stButton button {
    transition: all 0.3s ease !important;
    border-radius: 12px !important;
}

.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.2);
}

/* Smooth section transitions */
[data-testid="stVerticalBlock"] {
    transition: box-shadow 0.3s ease;
}

@media (prefers-reduced-motion: reduce) {
    div[data-testid="stAppViewContainer"] {
        animation: none !important;
    }

    .stButton button {
        transition: none !important;
    }
}


/* ===== RESPONSIVE QUIZGEN AI DESIGN ===== */

/* Main content width */
.main .block-container {
    max-width: 1400px;
    padding-left: 4%;
    padding-right: 4%;
}

/* Tablet screens */
@media screen and (max-width: 900px) {
    .main .block-container {
        padding-left: 3%;
        padding-right: 3%;
    }

    .hero-box {
        padding: 35px 25px;
    }

    .hero-box h2 {
        font-size: 30px;
    }

    .feature-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

/* Mobile screens */
@media screen and (max-width: 600px) {
    .main .block-container {
        padding-left: 16px;
        padding-right: 16px;
    }

    .hero-box {
        padding: 28px 20px;
        border-radius: 20px;
    }

    .hero-box h2 {
        font-size: 25px;
    }

    .hero-box p {
        font-size: 14px;
    }

    .hero-orb {
        width: 100px;
        height: 100px;
        right: 5%;
    }

    .hero-orb-two {
        width: 55px;
        height: 55px;
    }

    .feature-grid {
        grid-template-columns: 1fr;
        gap: 12px;
    }

    .feature-card {
        padding: 20px;
    }

    .quiz-title {
        font-size: 24px;
    }

    .score-ring {
        width: 160px;
        height: 160px;
    }

    .score-inner {
        width: 125px;
        height: 125px;
    }

    .score-inner h2 {
        font-size: 29px;
    }

    .result-stat {
        padding: 16px;
    }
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


# Animated hero section
hero_html = """
<div class="hero-box">
<div class="hero-orb"></div>
<div class="hero-orb-two"></div>

<div style="position:relative; z-index:2;">


<h2>Turn Your Notes Into Smart Quizzes.</h2>

<p>
Upload your study materials and let artificial
intelligence create interactive quizzes in seconds.
</p>

<div class="hero-features">
<div class="hero-feature">🧠 AI Powered</div>
<div class="hero-feature">📄 Multiple Documents</div>
<div class="hero-feature">⚡ Instant Questions</div>
<div class="hero-feature">🏆 Smart Scoring</div>
</div>
</div>
</div>
"""

st.markdown(hero_html, unsafe_allow_html=True)


# Animated feature cards
features_html = """
<div class="feature-grid">

<div class="feature-card">
<div class="feature-icon">🧠</div>
<h3>AI Powered</h3>
<p>Generate intelligent questions
from your study materials.</p>
</div>

<div class="feature-card">
<div class="feature-icon">📚</div>
<h3>Multiple Formats</h3>
<p>Upload PDF, Word, PowerPoint
and text documents.</p>
</div>

<div class="feature-card">
<div class="feature-icon">⚡</div>
<h3>Instant Generation</h3>
<p>Create quizzes quickly using
Google Gemini AI.</p>
</div>

<div class="feature-card">
<div class="feature-icon">🏆</div>
<h3>Smart Results</h3>
<p>Calculate scores and understand
answers with explanations.</p>
</div>

</div>
"""

st.markdown(features_html, unsafe_allow_html=True)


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

    file_size = uploaded_file.size / 1024

    file_type = uploaded_file.name.split(".")[-1].upper()

    upload_html = f"""
    <div class="upload-status">
        <div class="upload-icon">📄</div>
        <div>
            <h3>Document Ready!</h3>
            <p>{uploaded_file.name}</p>
            <p>{file_type} &nbsp; | &nbsp; {file_size:.1f} KB</p>
        </div>
    </div>
    """

    st.markdown(upload_html, unsafe_allow_html=True)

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
            st.session_state["submitted"] = False

            st.success("Your quiz has been generated!")

        except Exception as error:
            st.error(f"Error: {error}")



# ===== ANIMATED QUIZ DISPLAY =====

if "quiz" in st.session_state:

    quiz = st.session_state["quiz"]

    st.divider()

    st.markdown(
        '<div class="quiz-title">📝 Your Interactive Quiz</div>',
        unsafe_allow_html=True
    )

    answers = st.session_state.get("answers", {})

    # Live completion progress
    answered_count = sum(
        1 for value in answers.values()
        if value is not None and str(value).strip() != ""
    )

    total = len(quiz)

    st.markdown(
        f'<div class="quiz-progress-label">'
        f'Progress: {answered_count} / {total} questions answered'
        f'</div>',
        unsafe_allow_html=True
    )

    if total > 0:
        st.progress(answered_count / total)

    # Display questions
    for i, question in enumerate(quiz):

        with st.container(key=f"quiz_question_{i}"):

            st.subheader(f"Question {i + 1} of {total}")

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

    st.divider()

    # Submit quiz
    if not st.session_state.get("submitted", False):

        if st.button(
            "🚀 Submit My Quiz",
            type="primary",
            use_container_width=True
        ):

            score = 0

            for i, question in enumerate(quiz):

                user_answer = answers.get(i)

                if user_answer is not None:
                    if user_answer.strip().lower() == question["answer"].strip().lower():
                        score += 1

            st.session_state["submitted"] = True
            st.session_state["score"] = score

            st.rerun()

    # Display results
    if st.session_state.get("submitted", False):

        score = st.session_state["score"]
        
        score = st.session_state["score"]
        total = len(quiz)

        percentage = (score / total * 100) if total else 0

        answers = st.session_state["answers"]

        correct_count = score
        unanswered_count = sum(
            1 for i in range(total)
            if answers.get(i) is None or str(answers.get(i)).strip() == ""
        )

        incorrect_count = total - correct_count - unanswered_count

        st.markdown("""
        <div class="result-card">
            <h2>🏆 Quiz Completed!</h2>
            <p>Your learning performance at a glance.</p>
        </div>
        """, unsafe_allow_html=True)

        # Animated circular score
        score_html = f"""
        <div class="score-ring" style="--score: {percentage}%;">
            <div class="score-inner">
                <h2>{percentage:.0f}%</h2>
                <p>Overall Score</p>
            </div>
        </div>
        """

        st.markdown(score_html, unsafe_allow_html=True)

        # Statistics
        stats_html = f"""
        <div class="results-dashboard">

        <div class="result-stat">
            <div style="font-size:30px;">✅</div>
            <h2 style="color:#16a34a;">{correct_count}</h2>
            <p>Correct Answers</p>
        </div>

        <div class="result-stat">
            <div style="font-size:30px;">❌</div>
            <h2 style="color:#dc2626;">{incorrect_count}</h2>
            <p>Incorrect Answers</p>
        </div>

        <div class="result-stat">
            <div style="font-size:30px;">⏳</div>
            <h2 style="color:#d97706;">{unanswered_count}</h2>
            <p>Unanswered</p>
        </div>

        </div>
        """

        st.markdown(stats_html, unsafe_allow_html=True)

        # Performance feedback
        if percentage == 100:
            st.balloons()
            st.success("🌟 Perfect score! Outstanding performance!")
        elif percentage >= 70:
            st.success("🎉 Great job! You have a strong understanding.")
        elif percentage >= 40:
            st.info("👍 Good effort! Keep practising to improve.")
        else:
            st.warning("📚 Keep learning! Every attempt makes you better.")

        st.metric("Total Questions", total)


        
        st.subheader("📋 Answer Review")

        for i, question in enumerate(quiz):

            user_answer = answers.get(i)
            correct_answer = question["answer"]

            st.markdown(
                f"**Question {i + 1}: {question['question']}**"
            )

            if (
                user_answer is not None
                and user_answer.strip().lower()
                == correct_answer.strip().lower()
            ):
                st.success("Correct answer!")
            else:
                st.error(
                    f"Your answer: {user_answer or 'Not answered'}"
                )
                st.info(f"Correct answer: {correct_answer}")

            st.info(
                f"💡 Explanation: {question['explanation']}"
            )

            st.divider()

        if st.button("🔄 Generate Another Quiz"):
            st.session_state.pop("quiz", None)
            st.session_state["answers"] = {}
            st.session_state["submitted"] = False
            st.session_state.pop("score", None)
            st.rerun()


    
# Download quiz as JSON
if "quiz" in st.session_state:

    quiz_data = st.session_state["quiz"]

    json_data = json.dumps(
        quiz_data,
        indent=4,
        ensure_ascii=False
    )

    st.divider()
    st.subheader("📥 Download Your Quiz")

    st.download_button(
        label="Download Quiz (JSON)",
        data=json_data,
        file_name="QuizGen_AI_Quiz.json",
        mime="application/json"
    )

    # Create PDF
    pdf_buffer = BytesIO()
    pdf = canvas.Canvas(pdf_buffer, pagesize=A4)

    width, height = A4
    y = height - 50

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "QuizGen AI - Generated Quiz")

    y -= 40

    for i, question in enumerate(quiz_data):

        if y < 100:
            pdf.showPage()
            y = height - 50

        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(
            50, y, f"Question {i + 1}: {question['question'][:85]}"
        )

        y -= 20

        pdf.setFont("Helvetica", 10)

        for option in question.get("options", []):
            pdf.drawString(65, y, str(option)[:90])
            y -= 15

        y -= 20

    pdf.save()
    pdf_buffer.seek(0)

    st.download_button(
        label="Download Quiz (PDF)",
        data=pdf_buffer,
        file_name="QuizGen_AI_Quiz.pdf",
        mime="application/pdf"
    )


