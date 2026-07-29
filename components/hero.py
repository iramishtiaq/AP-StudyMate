import streamlit as st

def hero():
    st.markdown(
        """
        <div class="hero">
            <div class="hero-icon">🎓</div>
            <h1>AP StudyMate</h1>
            <h3>AI-Powered Learning Platform for AP Students</h3>
            <p>
                Learn faster with AI-powered tutoring, revision notes,
                and practice quizzes generated from your own study materials.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )