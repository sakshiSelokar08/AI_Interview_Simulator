
import streamlit as st
import io
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from interview_engine import (
    generate_question,
    evaluate_answer,
    extract_score,
    extract_resume_text
)




# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Interview Simulator",
    page_icon="🎯",
    layout="wide"
)


def create_pdf_report():

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    content = []

    # Report title
    content.append(Paragraph(
        "AI INTERVIEW SIMULATOR",
        styles["Title"]
    ))

    content.append(Paragraph(
        "Final Technical Interview Report",
        styles["Heading2"]
    ))

    content.append(Spacer(1, 20))

    # Candidate details
    content.append(Paragraph(
        f"<b>Candidate:</b> {escape(str(st.session_state.candidate))}",
        styles["Normal"]
    ))

    content.append(Paragraph(
        f"<b>Job Role:</b> {escape(str(st.session_state.role))}",
        styles["Normal"]
    ))

    content.append(Paragraph(
        f"<b>Experience:</b> {escape(str(st.session_state.experience))}",
        styles["Normal"]
    ))

    content.append(Paragraph(
        f"<b>Difficulty:</b> {escape(str(st.session_state.difficulty))}",
        styles["Normal"]
    ))

    # Score calculation
    valid_scores = [
        score for score in st.session_state.scores
        if score is not None
    ]

    average = (
        round(sum(valid_scores) / len(valid_scores), 2)
        if valid_scores else 0
    )

    percentage = round((average / 10) * 100, 2)

    content.append(Spacer(1, 20))
    content.append(Paragraph(
        "Performance Summary",
        styles["Heading2"]
    ))

    summary_data = [
        ["Questions Completed", "Valid Evaluations",
         "Average Score", "Percentage"],
        [
            str(len(st.session_state.answers)),
            str(len(valid_scores)),
            f"{average}/10",
            f"{percentage}%"
        ]
    ]

    summary_table = Table(summary_data, colWidths=[125, 125, 100, 90])

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#EAF0F8")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    content.append(summary_table)
    content.append(Spacer(1, 25))

    # Question-wise report
    content.append(Paragraph(
        "Question-wise Detailed Feedback",
        styles["Heading2"]
    ))

    labels = [
        "STRENGTHS:",
        "AREAS TO IMPROVE:",
        "IDEAL ANSWER:",
        "FINAL FEEDBACK:"
    ]

    def extract_section(text, label):

        if label not in text:
            return "Not provided."

        result = text.split(label, 1)[1]

        for next_label in labels:
            if next_label in result:
                result = result.split(next_label, 1)[0]

        return result.strip()

    for index, feedback in enumerate(st.session_state.feedback):

        content.append(Spacer(1, 15))

        content.append(Paragraph(
            f"Question {index + 1}",
            styles["Heading2"]
        ))

        question = escape(
            str(st.session_state.questions[index])
        )

        answer = escape(
            str(st.session_state.answers[index])
        )

        content.append(Paragraph(
            f"<b>Interview Question:</b> {question}",
            styles["Normal"]
        ))

        content.append(Spacer(1, 8))

        content.append(Paragraph(
            f"<b>Your Answer:</b> {answer}",
            styles["Normal"]
        ))

        score = st.session_state.scores[index]

        content.append(Spacer(1, 8))

        content.append(Paragraph(
            f"<b>Your Score:</b> {score}/10"
            if score is not None
            else "<b>Your Score:</b> N/A",
            styles["Normal"]
        ))

        feedback = str(feedback)

        for label in labels:

            section = extract_section(feedback, label)

            section = escape(section).replace("\n", "<br/>")

            content.append(Spacer(1, 8))

            content.append(Paragraph(
                f"<b>{escape(label)}</b><br/>{section}",
                styles["Normal"]
            ))

    doc.build(content)

    buffer.seek(0)

    return buffer.getvalue()



# ==========================================
# 2. APPLICATION HEADER
# ==========================================

st.title("🎯 AI Interview Simulator")

st.markdown(
    "### Practice Technical Interviews with AI"
)

st.caption(
    "Powered by LangChain and Google Gemini"
)

st.divider()


defaults = {
    "started": False,
    "candidate": "",
    "role": "Python Developer",
    "experience": "Fresher",
    "difficulty": "Easy",
    "total_questions": 5,
    "current_question": 0,
    "questions": [],
    "answers": [],
    "feedback": [],
    "scores": [],
    "resume_text": "",
    "completed": False
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# 4. SIDEBAR - INTERVIEW SETTINGS
# ==========================================

with st.sidebar:

    st.header("⚙️ Interview Settings")

    st.write("Configure your interview.")

    candidate = st.text_input(
        "Candidate Name",
        placeholder="Enter your name"
    )

    #resume upload
    uploaded_resume = st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"]
    )
    role = st.selectbox(
        "Select Job Role",
        [
            "Python Developer",
            "Data Scientist",
            "Machine Learning Engineer",
            "GenAI Engineer",
            "Data Analyst"
        ]
    )

    experience = st.selectbox(
        "Experience Level",
        [
            "Fresher",
            "1-2 Years",
            "3-5 Years"
        ]
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        [
            "Easy",
            "Medium",
            "Hard"
        ]
    )

    total_questions = st.slider(
        "Number of Questions",
        min_value=3,
        max_value=10,
        value=5
    )

    start_button = st.button(
        "🚀 Start Interview",
        use_container_width=True
    )


# ==========================================
# 5. START INTERVIEW
# ==========================================

if start_button:

    if not candidate.strip():

        st.error("Please enter your name.")

    else:

        try:

            resume_text = extract_resume_text(
                uploaded_resume
            )

            st.session_state.candidate = candidate.strip()

            st.session_state.role = role

            st.session_state.experience = experience

            st.session_state.difficulty = difficulty

            st.session_state.total_questions = total_questions

            st.session_state.resume_text = resume_text

            st.session_state.current_question = 0

            st.session_state.questions = []

            st.session_state.answers = []

            st.session_state.feedback = []

            st.session_state.scores = []

            st.session_state.started = True

            st.session_state.completed = False

            st.rerun()

        except Exception as error:

            st.error("Unable to read your resume PDF.")

            st.write(str(error))


# ==========================================
# 6. DISPLAY INTERVIEW DETAILS
# ==========================================

if st.session_state.started:

    st.subheader(
        f"Welcome, {st.session_state.candidate}!"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Job Role",
        st.session_state.role
    )

    col2.metric(
        "Experience",
        st.session_state.experience
    )

    col3.metric(
        "Difficulty",
        st.session_state.difficulty
    )

    completed_count = len(
        st.session_state.answers
    )

    progress = (
        completed_count /
        st.session_state.total_questions
    )

    st.progress(progress)

    st.caption(
        f"Completed {completed_count} of "
        f"{st.session_state.total_questions} questions"
    )

    st.divider()


# ==========================================
# 7. INTERVIEW QUESTION GENERATION
# ==========================================

if (
    st.session_state.started
    and not st.session_state.completed
):

    current = st.session_state.current_question

    # Check if all questions are completed.
    if current >= st.session_state.total_questions:

        st.session_state.completed = True

        st.rerun()


    # Generate a question only if it does not
    # already exist in the session history.

    if len(st.session_state.questions) <= current:

        with st.spinner(
            "🤖 AI is preparing a new question..."
        ):

            try:

               question = generate_question(
                    role=st.session_state.role,
                    experience=st.session_state.experience,
                    difficulty=st.session_state.difficulty,
                    previous_questions=st.session_state.questions,
                    resume_text=st.session_state.resume_text
                )
               st.session_state.questions.append(
                    question
                )

            except Exception as error:

                st.error(
                    "Unable to generate a new question."
                )

                st.code(str(error))

                st.stop()


    # ======================================
    # 8. DISPLAY CURRENT QUESTION
    # ======================================

    question = st.session_state.questions[current]

    st.subheader(
        f"Question {current + 1}"
    )

    st.info(question)


    # ======================================
    # 9. CANDIDATE ANSWER INPUT
    # ======================================

    answer = st.text_area(
        "Your Answer",
        placeholder="Type your answer here...",
        height=180,
        key=f"answer_{current}"
    )


    # ======================================
    # 10. SUBMIT AND EVALUATE ANSWER
    # ======================================

    if st.button(
        "Submit Answer",
        type="primary",
        use_container_width=True
    ):

        if not answer.strip():

            st.warning(
                "Please enter your answer first."
            )

        else:

            with st.spinner(
                "🧠 AI is evaluating your answer..."
            ):

                try:

                    feedback = evaluate_answer(
                        role=st.session_state.role,
                        question=question,
                        answer=answer
                    )

                    score = extract_score(feedback)

                    # Save candidate response and feedback.
                    st.session_state.answers.append(answer)

                    st.session_state.feedback.append(feedback)

                    st.session_state.scores.append(score)

                    # Move to the next question.
                    st.session_state.current_question += 1

                    st.rerun()

                except Exception as error:

                    st.error(
                        "Evaluation failed. "
                        "Your answer has not been saved."
                    )

                    st.code(str(error))


# ==========================================
# 11. FINAL INTERVIEW REPORT
# ==========================================

if st.session_state.completed:

    st.balloons()

    st.success(
        "Congratulations! Your interview is completed."
    )

    st.header("🏆 Final Interview Report")

    st.write(
        f"Candidate: {st.session_state.candidate}"
    )

    st.write(
        f"Job Role: {st.session_state.role}"
    )

    st.write(
        f"Experience: {st.session_state.experience}"
    )

    st.write(
        f"Difficulty: {st.session_state.difficulty}"
    )

    valid_scores = [
        score
        for score in st.session_state.scores
        if score is not None
    ]

    # ======================================
    # SCORE SUMMARY
    # ======================================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Questions Completed",
        len(st.session_state.answers)
    )

    col2.metric(
        "Valid Evaluations",
        len(valid_scores)
    )

    if valid_scores:

        average = round(
            sum(valid_scores) / len(valid_scores),
            2
        )

        col3.metric(
            "Average Score",
            f"{average}/10"
        )

        st.progress(
            min(average / 10, 1.0)
        )

    else:

        col3.metric(
            "Average Score",
            "N/A"
        )

        st.warning(
            "No valid scores could be extracted."
        )


    # ======================================
    # QUESTION-WISE FEEDBACK
    # ======================================

    st.subheader("📋 Question-wise Feedback")

    for index, feedback in enumerate(
        st.session_state.feedback
    ):

        with st.expander(
            f"Question {index + 1} — View Evaluation"
        ):

            st.markdown("**Interview Question:**")

            st.write(
                st.session_state.questions[index]
            )

            st.markdown("**Your Answer:**")

            st.write(
                st.session_state.answers[index]
            )

            score = st.session_state.scores[index]

            if score is not None:

                st.metric(
                    "Your Score",
                    f"{score}/10"
                )

            st.markdown("**AI Feedback:**")

            st.markdown(feedback)

   
    # ======================================
    # DOWNLOAD PDF REPORT
    # ======================================

    pdf_file = create_pdf_report()

    st.download_button(
        label="📥 Download Interview Report (PDF)",
        data=pdf_file,
        file_name="AI_Interview_Report.pdf",
        mime="application/pdf"
    )
 


    # ======================================
    # 12. START NEW INTERVIEW
    # ======================================

    st.divider()

    if st.button(
        "🔄 Start New Interview",
        use_container_width=True
    ):

        st.session_state.started = False

        st.session_state.completed = False

        st.session_state.current_question = 0

        st.session_state.questions = []

        st.session_state.answers = []

        st.session_state.feedback = []

        st.session_state.scores = []

        st.rerun()


# ==========================================
# 13. HOME SCREEN
# ==========================================

if not st.session_state.started:

    st.info(
        "Configure your interview settings "
        "from the sidebar and click Start Interview."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Interviewer", "Ready")

    col2.metric("Supported Roles", "5")

    col3.metric("Questions", "3–10")

    st.subheader("What will you learn?")

    st.markdown("""
    - Improve technical interview skills.
    - Practice real-world interview questions.
    - Receive AI-generated feedback.
    - Identify strengths and weaknesses.
    - Prepare for technical job interviews.
    """)