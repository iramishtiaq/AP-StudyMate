from utils.session import initialize_session
from components.ui import load_css
from components.hero import hero
from components.course_card import course_card
from components.feature_card import feature_card
from config import COURSES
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
        st.session_state.course_id = "ap_csa"
        st.session_state.course = COURSES["ap_csa"]["name"]

with col2:

    if course_card(
        icon="🌐",
        title="AP CSP",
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
        st.session_state.course_id = "ap_csp"
        st.session_state.course = COURSES["ap_csp"]["name"]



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