import streamlit as st
from services.rag_pipeline import RAGPipeline

@st.cache_resource
def get_rag_pipeline():
    return RAGPipeline()