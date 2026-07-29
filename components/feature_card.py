import streamlit as st


def feature_card(icon, title, description):
    with st.container(border=True):

        st.markdown(
            f"<div style='text-align:center;font-size:50px'>{icon}</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            f"<h3 style='text-align:center'>{title}</h3>",
            unsafe_allow_html=True,
        )

        st.write(description)