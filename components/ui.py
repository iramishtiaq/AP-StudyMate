import streamlit as st

def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
def page_header(title, subtitle):
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(90deg,#2563EB,#3B82F6);
            padding:30px;
            border-radius:16px;
            color:white;
            margin-bottom:25px;
        ">
            <h1 style="margin:0;">{title}</h1>
            <p style="margin-top:8px;font-size:18px;">
                {subtitle}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
