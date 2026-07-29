import streamlit as st

from services.rag_cache import get_rag_pipeline
from utils.mermaid import render_mermaid
from components.page_header import page_header

st.set_page_config(
    page_title="Revise",
    page_icon="📖"
)

page_header(
    "🧠 Revise",
    "Generate summaries, mind maps, revision notes, and key concepts."
)

st.write(
    "Generate AI-powered revision materials from your uploaded study notes."
)

# --------------------------------------------------
# Revision Tool Selection
# --------------------------------------------------

revision_type = st.radio(
    "Choose a revision tool:",
    [
        "📄 Summary",
        "🧠 AI Mind Map",
        "🔑 Key Concepts",
        "📝 Revision Notes"
    ]
)

# --------------------------------------------------
# Tool Description
# --------------------------------------------------

tool_descriptions = {
    "📄 Summary":
        "Generate a concise overview of the uploaded study material.",

    "🧠 AI Mind Map":
        "Visualize the relationships between important concepts using an AI-generated mind map.",

    "🔑 Key Concepts":
        "Extract the most important concepts for quick revision.",

    "📝 Revision Notes":
        "Generate well-structured revision notes for studying."
}

st.info(tool_descriptions[revision_type])

# --------------------------------------------------
# Generate Button
# --------------------------------------------------

if st.button("✨ Generate", use_container_width=True):

    rag = get_rag_pipeline()

    with st.spinner("Generating revision material..."):

        if revision_type == "📄 Summary":
            result = rag.generate_revision("summary")

        elif revision_type == "🧠 AI Mind Map":
            result = rag.generate_revision("mindmap")

        elif revision_type == "🔑 Key Concepts":
            result = rag.generate_revision("key_concepts")

        else:
            result = rag.generate_revision("revision_notes")

    st.success("Revision material generated successfully!")

    st.divider()

    st.subheader("✨ Result")

    # --------------------------------------------------
    # AI Mind Map
    # --------------------------------------------------

    if revision_type == "🧠 AI Mind Map":

        # Remove markdown fences
        result = result.replace("```mermaid", "")
        result = result.replace("```", "")
        result = result.strip()

        # Clean lines
        cleaned_lines = []

        for line in result.splitlines():
            line = line.rstrip()
            line = line.rstrip(".;")
            cleaned_lines.append(line)

        # Ensure a valid Mermaid root node
        if len(cleaned_lines) > 1:

            second = cleaned_lines[1].strip()

            if not second.startswith("root"):
                cleaned_lines[1] = f"  root(({second}))"

        result = "\n".join(cleaned_lines)

        # Render visual mind map
        render_mermaid(result)

        # Optional debug view
        with st.expander("🔍 View Mermaid Code"):
            st.code(result, language="text")

    # --------------------------------------------------
    # Other Revision Tools
    # --------------------------------------------------

    else:

        st.markdown(result)

        filename_map = {
            "📄 Summary": "summary.md",
            "🧠 AI Mind Map": "mind_map.md",
            "🔑 Key Concepts": "key_concepts.md",
            "📝 Revision Notes": "revision_notes.md",
        }

        st.download_button(
            label="📥 Download",
            data=result,
            file_name=filename_map[revision_type],
            mime="text/markdown",
            use_container_width=True
        )