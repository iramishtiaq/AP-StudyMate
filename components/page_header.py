import streamlit as st


def page_header(title, subtitle):
    st.markdown(f"# {title}")
    st.caption(subtitle)
    st.divider()