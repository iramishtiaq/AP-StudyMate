import streamlit as st
import tempfile
import os

from utils.session import initialize_session
from services.document_processor import DocumentProcessor
from services.rag_cache import get_rag_pipeline
from components.ui import page_header
from components.page_header import page_header
initialize_session()
page_header(
    "📤 Upload Notes",
    "Upload PDFs and PowerPoint presentations to build your AI knowledge base."
)

# -------------------------------------------------
# Check Course Selection
# -------------------------------------------------
if not st.session_state.course:
    st.warning("⚠ Please select an AP course first from the Home page.")
    st.stop()

st.success(f"Current Course: {st.session_state.course}")

st.write(
    """
Upload your study materials.

### Supported file types
- 📄 PDF
- 📊 PowerPoint (.pptx)

### Upload limits
- 📁 Maximum **10 files** per upload
- 📦 Maximum **20 MB** per file
"""
)

uploaded_files = st.file_uploader(
    "Choose your files",
    type=["pdf", "pptx"],
    accept_multiple_files=True
)
# -----------------------------
# Upload Validation
# -----------------------------
MAX_FILES = 10
MAX_FILE_SIZE_MB = 20

if uploaded_files:

    # Check number of files
    if len(uploaded_files) > MAX_FILES:
        st.error(f"You can upload a maximum of {MAX_FILES} files at a time.")
        st.stop()

    # Check file size
    for file in uploaded_files:
        size_mb = file.size / (1024 * 1024)

        if size_mb > MAX_FILE_SIZE_MB:
            st.error(
                f"❌ {file.name} exceeds the maximum file size of {MAX_FILE_SIZE_MB} MB."
            )
            st.stop()

if uploaded_files:

    st.subheader("Uploaded Files")

    for file in uploaded_files:
        st.write(f"✅ {file.name}")

    if st.button("🚀 Build Knowledge Base", use_container_width=True):

        all_chunks = []

        progress = st.progress(0)
        status = st.empty()

        try:

            total_files = len(uploaded_files)

            for index, uploaded_file in enumerate(uploaded_files):

                status.info(f"📄 Processing {uploaded_file.name}...")

                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=os.path.splitext(uploaded_file.name)[1]
                ) as tmp_file:

                    tmp_file.write(uploaded_file.getbuffer())
                    temp_path = tmp_file.name

                # Process document
                chunks = DocumentProcessor.process_document(
                    temp_path,
                    uploaded_file.name
                )
                all_chunks.extend(chunks)

                # Delete temporary file
                os.remove(temp_path)

                progress.progress((index + 1) / total_files)

            # Build vector database
            status.info("🧠 Creating knowledge base...")
            DocumentProcessor.build_knowledge_base(all_chunks)
            # Clear cached RAG pipeline so it reloads the new database
            get_rag_pipeline.clear()
            # Reset chat after new upload
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": (
                        "👋 Hi! I'm **AP StudyMate**.\n\n"
                        "Your new study materials have been processed successfully."
                    ),
                }
            ]

            status.success("✅ Knowledge base created successfully!")

            st.success(
                "🎉 Your documents are ready!\n\n"
                "Go to the **Learn** page and start asking questions."
            )

            st.balloons()

        except Exception as e:
            st.error(f"❌ Error: {e}")