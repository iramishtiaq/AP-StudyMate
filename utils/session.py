import streamlit as st


def initialize_session():
    """Initialize all session variables."""

    if "course" not in st.session_state:
        st.session_state.course = None

    if "documents_uploaded" not in st.session_state:
        st.session_state.documents_uploaded = False