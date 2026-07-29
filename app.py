from utils.session import initialize_session
from components.ui import load_css
from components.hero import hero
from components.course_card import course_card
from components.feature_card import feature_card

import streamlit as st

# ======================================================
# Initialize App
# ======================================================

initialize_session()

st.set_page_config(
    page_title="AP StudyMate",
    page_icon="🎓",
    layout="wide",
)

load_css()

# ======================================================
# Hero Section
# ======================================================

hero()

# ======================================================
# Platform Overview
# ======================================================

st.markdown("## 🚀 Platform Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Courses", "2")

with col2:
    st.metric("AI Features", "4")

with col3:
    st.metric("Learning", "24/7")

# ======================================================
# Course Selection
# ======================================================

st.divider()

st.markdown("## 📚 Choose Your AP Course")
st.caption("Select a course to begin your personalized AI learning journey.")

col1, col2 = st.columns(2, gap="large")

with col1:

    if course_card(
        icon="💻",
        title="AP Computer Science A",
        description="Master Java programming, Object-Oriented Programming, data structures, and AP CSA exam concepts.",
        features=[
            "AI Tutor",
            "Interactive Learning",
            "Revision Notes",
            "Practice Quiz",
            "Exam Preparation",
        ],
        button_text="🚀 Start Learning",
        key="csa",
    ):
        st.session_state.course = "AP Computer Science A"

with col2:

    if course_card(
        icon="🌐",
        title="AP Computer Science Principles",
        description="Explore computing, the Internet, cybersecurity, data, and artificial intelligence.",
        features=[
            "AI Tutor",
            "Interactive Learning",
            "Revision Notes",
            "Practice Quiz",
            "Exam Preparation",
        ],
        button_text="🚀 Start Learning",
        key="csp",
    ):
        st.session_state.course = "AP Computer Science Principles"

# ======================================================
# Features
# ======================================================

st.divider()

st.markdown("## ⭐ Everything You Need to Succeed")
st.caption("Study smarter with AI-powered learning tools.")

c1, c2, c3, c4 = st.columns(4)

with c1:
    feature_card(
        "📤",
        "Upload",
        "Upload PDFs and PowerPoint presentations to build your personal AI knowledge base."
    )

with c2:
    feature_card(
        "📖",
        "Learn",
        "Chat with your AI tutor and receive answers grounded in your uploaded study materials."
    )

with c3:
    feature_card(
        "🧠",
        "Revise",
        "Generate concise summaries, revision notes, and key concepts instantly."
    )

with c4:
    feature_card(
        "🎯",
        "Practice",
        "Strengthen your understanding with AI-generated quizzes and practice activities."
    )

# ======================================================
# Selected Course
# ======================================================

if st.session_state.get("course"):

    st.divider()

    st.success(f"🎉 Selected Course: **{st.session_state.course}**")

    st.info(
        """
### Next Step

Upload your study materials to create your personalized AI knowledge base.

Once uploaded, you can:

- 📖 Learn with your AI tutor
- 🧠 Generate revision notes
- 🎯 Practice with AI-generated quizzes
"""
    )

    if st.button(
        "📤 Continue to Upload Materials",
        use_container_width=True,
    ):
        st.switch_page("pages/1_📤_Upload.py")

# ======================================================
# Footer
# ======================================================

st.divider()

st.markdown(
    """
<div style="text-align:center; color:gray; padding:20px">

### 🎓 AP StudyMate

AI-Powered Learning Platform for AP Students

Built with ❤️ using Streamlit • LangChain • ChromaDB • OpenAI

© 2026 AP StudyMate

</div>
""",
    unsafe_allow_html=True,
)