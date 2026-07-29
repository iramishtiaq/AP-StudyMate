import streamlit as st
from services.rag_cache import get_rag_pipeline

from components.ui import page_header
# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(page_title="Learn", page_icon="📚")
page_header(
    "📚 Learn",
    "Ask questions about your uploaded study materials."
)

# -------------------------------------------------
# Sidebar
# -------------------------------------------------
st.sidebar.header("⚙️ Learning Settings")

tutor_mode = st.sidebar.toggle(
    "👨‍🏫 Enable AI Tutor",
    value=False,
    help="""
OFF → Study Mode
Answers only from your uploaded study materials.

ON → Tutor Mode
Uses your uploaded notes as the primary source and may add
clear explanations and examples to improve understanding.
"""
)

if tutor_mode:
    st.sidebar.success(
        "👨‍🏫 **Tutor Mode**\n\n"
        "You'll receive richer explanations and examples."
    )
else:
    st.sidebar.info(
        "📖 **Study Mode**\n\n"
        "Answers will come only from your uploaded notes."
    )

# Clear chat button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# -------------------------------------------------
# Initialize Chat History
# -------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "👋 Hi! I'm **AP StudyMate**.\n\n"
                "Upload your study material and ask me anything!"
            ),
        }
    ]

# -------------------------------------------------
# Display Chat History
# -------------------------------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -------------------------------------------------
# Chat Input
# -------------------------------------------------
question = st.chat_input("Ask a question...")

if question:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            rag = get_rag_pipeline()

            mode = "tutor" if tutor_mode else "study"

            answer = rag.ask(question, mode=mode)

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )