import streamlit as st
from services.rag_cache import get_rag_pipeline
from components.page_header import page_header
from services.conversation_cache import ConversationCache
from services.feedback_logger import log_feedback
from config import COURSES

course = COURSES[
    st.session_state.get("course_id", "ap_csa")
]

st.caption(
    f"{course['icon']} Current Course: {course['name']}"
)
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
# Clear chat button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []

    if "conversation_cache" in st.session_state:
        st.session_state.conversation_cache.clear()

    for key in list(st.session_state.keys()):
        if (
            key.startswith("feedback_")
            or key.startswith("helpful_")
            or key.startswith("not_helpful_")
        ):
            del st.session_state[key]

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
if "conversation_cache" not in st.session_state:
    st.session_state.conversation_cache = ConversationCache()

def display_assistant_metadata(message):
    """
    Display confidence and source citations for a stored assistant message.
    """

    guardrail = message.get("guardrail_triggered", False)
    confidence = message.get("confidence")
    sources = message.get("sources", [])
    message_tutor_mode = message.get("tutor_mode", False)

    if guardrail:
        return

    if confidence == "High":
        st.success("🟢 Retrieval Confidence: High")
    elif confidence == "Medium":
        st.warning("🟡 Retrieval Confidence: Medium")
    elif confidence == "Low":
        st.error("🔴 Retrieval Confidence: Low")

    if not sources:
        return

    title = (
        "📚 Based on your uploaded notes"
        if message_tutor_mode
        else "📚 Sources"
    )

    with st.expander(title):

        if message_tutor_mode:
            st.info(
                "This explanation was generated using your uploaded notes "
                "as the primary source and enhanced with AI explanations "
                "and examples."
            )

        displayed = set()

        for doc in sources:
            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page", "Unknown")

            extension = source.split(".")[-1].lower()

            if extension == "pdf" and isinstance(page, int):
                page += 1

            if extension == "pptx":
                citation = f"{source} — Slide {page}"
            else:
                citation = f"{source} — Page {page}"

            if citation not in displayed:
                displayed.add(citation)
                st.write(f"📄 {citation}")
# -------------------------------------------------
# Display Chat History
# -------------------------------------------------
for index, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):

        if (
            message["role"] == "assistant"
            and message.get("guardrail_triggered", False)
        ):
            st.warning(message["content"])
        else:
            st.markdown(message["content"])

        if message["role"] == "assistant":
            display_assistant_metadata(message)

        if (
            message["role"] == "assistant"
            and message.get("question")
        ):
            feedback_key = f"feedback_{index}"

            col1, col2 = st.columns(2)

            with col1:
                if st.button(
                    "👍 Helpful",
                    key=f"helpful_{index}",
                    disabled=feedback_key in st.session_state,
                ):
                    log_feedback(
                        question=message["question"],
                        answer=message["content"],
                        feedback="Helpful",
                    )

                    st.session_state[feedback_key] = "Helpful"
                    st.rerun()

            with col2:
                if st.button(
                    "👎 Not Helpful",
                    key=f"not_helpful_{index}",
                    disabled=feedback_key in st.session_state,
                ):
                    log_feedback(
                        question=message["question"],
                        answer=message["content"],
                        feedback="Not Helpful",
                    )

                    st.session_state[feedback_key] = "Not Helpful"
                    st.rerun()

            if feedback_key in st.session_state:
                st.caption("Thanks for your feedback!")
# -------------------------------------------------
# Chat Input
# -------------------------------------------------
question = st.chat_input("Ask a question...")

if question:
    recent_history = [
                message
                for message in st.session_state.messages[:-1]
                if message.get("content")
                and not message["content"].startswith("👋 Hi!")
                and "couldn't find" not in message["content"].lower()
                and "not enough relevant information" not in message["content"].lower()
            ][-6:]
    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.spinner("Thinking..."):

        rag = get_rag_pipeline()
        mode = "tutor" if tutor_mode else "study"

        result = rag.ask(
            question,
            mode=mode,
            chat_history=recent_history,
            conversation_cache=st.session_state.conversation_cache,
        )

    answer = result["answer"]
    warning = result.get("warning", "")
    sources = result["sources"]
    confidence = result["confidence"]
    guardrail = result["guardrail_triggered"]

    assistant_content = warning if guardrail else answer

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_content,
            "question": question,
            "sources": sources,
            "confidence": confidence,
            "guardrail_triggered": guardrail,
            "tutor_mode": tutor_mode,
        }
    )

    st.rerun()