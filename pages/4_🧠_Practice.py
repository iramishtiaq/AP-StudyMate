import streamlit as st
from services.rag_pipeline import RAGPipeline
from components.page_header import page_header
# ==========================
# Session State
# ==========================

if "quiz" not in st.session_state:
    st.session_state.quiz = []

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "submitted" not in st.session_state:
    st.session_state.submitted = False
# Flashcards
if "flashcards" not in st.session_state:
    st.session_state.flashcards = []

if "current_card" not in st.session_state:
    st.session_state.current_card = 0

if "show_answer" not in st.session_state:
    st.session_state.show_answer = False
if "true_false" not in st.session_state:
    st.session_state.true_false = []

if "tf_current" not in st.session_state:
    st.session_state.tf_current = 0

if "tf_score" not in st.session_state:
    st.session_state.tf_score = 0

if "tf_submitted" not in st.session_state:
    st.session_state.tf_submitted = False

if "fill_blank" not in st.session_state:
    st.session_state.fill_blank = []

if "fb_submitted" not in st.session_state:
    st.session_state.fb_submitted = False
# ==========================
# Initialize RAG Pipeline
# ==========================

pipeline = RAGPipeline()
# ==========================
# Page Header
# ==========================
page_header(
    "🎯 Practice",
    "Challenge yourself with AI-generated quizzes and interactive activities."
)

st.markdown("""
<style>

.flashcard-area div.stButton > button {
    min-height: 320px;
    width: 100%;
    border-radius: 20px;
    border: 2px solid #dbe4f0;
    background: white;
    box-shadow: 0 6px 18px rgba(0,0,0,.08);

    font-size: 24px;
    font-weight: 600;
    white-space: pre-wrap;
    line-height: 1.7;

    transition: all .2s ease;
}

.flashcard-area div.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 22px rgba(0,0,0,.15);
    border-color: #4f8bf9;
}

</style>
""", unsafe_allow_html=True)




# ============================================================
# Quiz Setup Screen
# Show ONLY before a quiz has been generated
# ============================================================

if (
    not st.session_state.quiz
    and not st.session_state.flashcards
    and not st.session_state.true_false
    and not st.session_state.fill_blank
):

    activities = {
        "📝 Multiple Choice Quiz": "quiz",
        "🃏 Flashcards": "flashcards",
        "✅ True / False": "true_false",
        "✍️ Fill in the Blank": "fill_blank",
    }

    activity_label = st.selectbox(
        "Choose Activity",
        list(activities.keys())
    )

    activity = activities[activity_label]

    difficulty = st.selectbox(
        "Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    num_questions = st.selectbox(
        "Number of Questions",
        [5, 10, 15]
    )

    if st.button("🚀 Generate Practice", use_container_width=True):

        with st.spinner("🧠 Generating your practice activity..."):

            if activity == "quiz":

                quiz = pipeline.generate_quiz(
                    difficulty=difficulty,
                    num_questions=num_questions
                )

                if not quiz:
                    st.error("Unable to generate quiz. Please try again.")
                    st.stop()

                st.session_state.quiz = quiz
                st.session_state.current_question = 0
                st.session_state.score = 0
                st.session_state.submitted = False
                st.rerun()

            elif activity == "flashcards":

                flashcards = pipeline.generate_flashcards(
                    difficulty=difficulty,
                    num_cards=num_questions
                )

                if not flashcards:
                    st.error("Unable to generate flashcards. Please try again.")
                    st.stop()

                st.session_state.flashcards = flashcards
                st.session_state.current_card = 0
                st.session_state.show_answer = False
                st.session_state.flashcard_difficulty = difficulty
                st.rerun()


            elif activity == "true_false":

                true_false = pipeline.generate_true_false(
                    difficulty=difficulty,
                    num_questions=num_questions
            )

                if not true_false:
                    st.error("Unable to generate True / False questions. Please try again.")
                    st.stop()

                st.session_state.true_false = true_false
                st.session_state.tf_current = 0
                st.session_state.tf_score = 0
                st.session_state.tf_submitted = False

                st.rerun()

            elif activity == "fill_blank":

                fill_blank = pipeline.generate_fill_blank(
                    difficulty=difficulty,
                    num_questions=num_questions
                )

                if not fill_blank:
                    st.error("Unable to generate Fill in the Blank questions.")
                    st.stop()

                # Save generated questions
                st.session_state.fill_blank = fill_blank
                st.session_state.fb_submitted = False

                # Remove previous answers
                for key in list(st.session_state.keys()):
                    if key.startswith("fb_answer_"):
                        del st.session_state[key]

                st.rerun()
# ============================================================
# Quiz Screen
# Show ONLY after a quiz has been generated
# ============================================================

if st.session_state.quiz:

    # ==========================
    # Quiz Complete
    # ==========================

    if st.session_state.current_question >= len(st.session_state.quiz):

        st.balloons()

        st.success("🎉 Quiz Completed!")

        total = len(st.session_state.quiz)
        score = st.session_state.score
        accuracy = (score / total) * 100

        st.metric("Score", f"{score} / {total}")
        st.metric("Accuracy", f"{accuracy:.0f}%")

        st.divider()

        if st.button("🔄 Retry Quiz", use_container_width=True):

            st.session_state.current_question = 0
            st.session_state.score = 0
            st.session_state.submitted = False

            st.rerun()

        if st.button("🏠 Back to Practice", use_container_width=True):

                # Reset all activities
            st.session_state.quiz = []
            st.session_state.flashcards = []
            st.session_state.true_false = []

            # Reset quiz state
            st.session_state.current_question = 0
            st.session_state.score = 0
            st.session_state.submitted = False

            # Reset flashcard state
            st.session_state.current_card = 0
            st.session_state.show_answer = False

            # Reset True/False state
            st.session_state.tf_current = 0
            st.session_state.tf_score = 0
            st.session_state.tf_submitted = False

            st.rerun()

        st.stop()
    question = st.session_state.quiz[
        st.session_state.current_question
    ]

    # Progress Bar
    progress = (
        st.session_state.current_question + 1
    ) / len(st.session_state.quiz)

    st.progress(progress)

    # Question Number
    st.subheader(
        f"Question {st.session_state.current_question + 1} "
        f"of {len(st.session_state.quiz)}"
    )

    # Current Score
    st.caption(f"⭐ Score: {st.session_state.score}")

    # Question
    st.write(question["question"])

    # Options
    selected_answer = st.radio(
        "Choose your answer:",
        question["options"],
        key=f"question_{st.session_state.current_question}"
    )

    # --------------------------
    # Submit Answer
    # --------------------------

    if not st.session_state.submitted:

        if st.button("✅ Submit Answer", use_container_width=True):

            st.session_state.submitted = True

            if selected_answer == question["answer"]:
                st.session_state.score += 1

            st.rerun()

    # --------------------------
    # Feedback
    # --------------------------

    if st.session_state.submitted:

        if selected_answer == question["answer"]:
            st.success("✅ Correct!")
        else:
            st.error("❌ Incorrect!")

        st.write(f"**Correct Answer:** {question['answer']}")

        st.info(question["explanation"])
    # --------------------------
    # Next Question
    # --------------------------

    if st.session_state.submitted:

        if st.button("➡ Next Question", use_container_width=True):

            st.session_state.current_question += 1
            st.session_state.submitted = False

            st.rerun()
# ============================================================
# Flashcards
# ============================================================
flashcard_container = st.container()

with flashcard_container:
    if st.session_state.flashcards:

        if st.session_state.current_card >= len(st.session_state.flashcards):

            st.balloons()
            st.success("🎉 Flashcards Completed!")

            st.write(
                f"You reviewed {len(st.session_state.flashcards)} flashcards."
            )

            col1, col2 = st.columns(2)

            with col1:
                if st.button("🔄 Review Again", use_container_width=True):
                    st.session_state.current_card = 0
                    st.session_state.show_answer = False
                    st.rerun()

            with col2:
                if st.button("🏠 Back to Practice", use_container_width=True):
                    st.session_state.flashcards = []
                    st.session_state.current_card = 0
                    st.session_state.show_answer = False
                    st.rerun()

            st.stop()
        card_data = st.session_state.flashcards[
        st.session_state.current_card
        ]

        progress = (
            st.session_state.current_card + 1
        ) / len(st.session_state.flashcards)

        st.progress(progress)

        st.subheader(
            f"🃏 Flashcard {st.session_state.current_card + 1} "
            f"of {len(st.session_state.flashcards)}"
        )
        difficulty = st.session_state.get("flashcard_difficulty", "Easy")
        badge = {
            "Easy": "🟢 Easy",
            "Medium": "🟡 Medium",
            "Hard": "🔴 Hard"
        }

        st.caption(f"Difficulty: {badge[difficulty]}")
        st.markdown('<div class="flashcard-area">', unsafe_allow_html=True)
        if not st.session_state.show_answer:

            if st.button(
            f"""

        🃏 FLASHCARD


        {card_data["front"]}


        👆 Click anywhere to reveal the answer

        """,
                use_container_width=True,
                key=f"front_{st.session_state.current_card}",
            ):

                st.session_state.show_answer = True
                st.rerun()

        else:

            if st.button(
                f"""

        ✅ ANSWER


        {card_data["back"]}


        👆 Click anywhere for the next card

        """,
                use_container_width=True,
                key=f"back_{st.session_state.current_card}",
            ):

                st.session_state.current_card += 1
                st.session_state.show_answer = False
                st.rerun()

# ============================================================
# True / False
# ============================================================

if st.session_state.true_false:

    # ==========================
    # Activity Complete
    # ==========================

    if st.session_state.tf_current >= len(st.session_state.true_false):

        st.balloons()

        st.success("🎉 True / False Completed!")

        total = len(st.session_state.true_false)
        score = st.session_state.tf_score
        accuracy = (score / total) * 100

        st.metric("Score", f"{score} / {total}")
        st.metric("Accuracy", f"{accuracy:.0f}%")

        st.divider()

        if st.button("🔄 Retry", use_container_width=True):

            st.session_state.tf_current = 0
            st.session_state.tf_score = 0
            st.session_state.tf_submitted = False

            st.rerun()

        if st.button("🏠 Back to Practice", use_container_width=True):

                # Reset all activities
                st.session_state.quiz = []
                st.session_state.flashcards = []
                st.session_state.true_false = []

                # Reset quiz state
                st.session_state.current_question = 0
                st.session_state.score = 0
                st.session_state.submitted = False

                # Reset flashcard state
                st.session_state.current_card = 0
                st.session_state.show_answer = False

                # Reset True/False state
                st.session_state.tf_current = 0
                st.session_state.tf_score = 0
                st.session_state.tf_submitted = False

                st.rerun()

        st.stop()

    # ==========================
    # Current Question
    # ==========================

    question = st.session_state.true_false[
        st.session_state.tf_current
    ]

    progress = (
        st.session_state.tf_current + 1
    ) / len(st.session_state.true_false)

    st.progress(progress)

    st.subheader(
        f"Question {st.session_state.tf_current + 1} "
        f"of {len(st.session_state.true_false)}"
    )

    st.caption(f"⭐ Score: {st.session_state.tf_score}")

    st.write(question["statement"])

    selected_answer = st.radio(
        "Choose your answer:",
        ["True", "False"],
        key=f"tf_{st.session_state.tf_current}"
    )

    # ==========================
    # Submit Answer
    # ==========================

    if not st.session_state.tf_submitted:

        if st.button("✅ Submit Answer", use_container_width=True):

            st.session_state.tf_submitted = True

            selected = selected_answer == "True"

            if selected == question["answer"]:
                st.session_state.tf_score += 1

            st.rerun()

    # ==========================
    # Feedback
    # ==========================

    if st.session_state.tf_submitted:

        selected = selected_answer == "True"

        if selected == question["answer"]:
            st.success("✅ Correct!")
        else:
            st.error("❌ Incorrect!")

        correct = "True" if question["answer"] else "False"

        st.write(f"**Correct Answer:** {correct}")

        st.info(question["explanation"])

    # ==========================
    # Next Question
    # ==========================

    if st.session_state.tf_submitted:

        if st.button("➡ Next Question", use_container_width=True):

            st.session_state.tf_current += 1
            st.session_state.tf_submitted = False

            st.rerun()

# ==========================
# Fill in the Blank
# ==========================

if st.session_state.fill_blank:

    st.subheader("✍️ Fill in the Blank")

    questions = st.session_state.fill_blank

    # -------------------------
    # Worksheet
    # -------------------------

    for i, question in enumerate(questions):

        st.markdown(f"### Question {i + 1}")

        st.info(question["sentence"])

        st.text_input(
            "Your Answer",
            key=f"fb_answer_{i}"
        )

        st.divider()

    # -------------------------
    # Submit Answers
    # -------------------------

    if not st.session_state.fb_submitted:

        if st.button("Submit Answers", use_container_width=True):
            st.session_state.fb_submitted = True
            st.rerun()

    # -------------------------
    # Results
    # -------------------------

    if st.session_state.fb_submitted:

        score = 0

        st.subheader("Results")

        for i, question in enumerate(questions):

            user = st.session_state.get(
                f"fb_answer_{i}",
                ""
            ).strip().lower()

            correct = question["answer"].strip().lower()

            if user == correct:
                score += 1
                st.success(f"✅ Question {i+1}: Correct")
            else:
                st.error(f"❌ Question {i+1}: Incorrect")

            st.write(f"**Your Answer:** {user if user else 'No answer'}")
            st.write(f"**Correct Answer:** {question['answer']}")
            st.caption(question["explanation"])

            st.divider()

        st.success("🎉 Practice Complete!")

        st.metric(
            "Final Score",
            f"{score}/{len(questions)}"
        )

        # -------------------------
        # Try Again
        # -------------------------

        if st.button("🔄 Try Again", use_container_width=True):

            st.session_state.fill_blank = []
            st.session_state.fb_submitted = False

            for key in list(st.session_state.keys()):
                if key.startswith("fb_answer_"):
                    del st.session_state[key]

            st.rerun()