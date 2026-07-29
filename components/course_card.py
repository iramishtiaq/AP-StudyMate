import streamlit as st


def course_card(
    icon,
    title,
    description,
    features,
    button_text,
    key,
):
    """
    Display a course card.
    Returns True when the button is clicked.
    """

    with st.container(border=True):

        st.markdown(
            f"<div style='text-align:center;font-size:60px'>{icon}</div>",
            unsafe_allow_html=True,
        )

        st.markdown(f"## {title}")

        st.caption(description)

        st.divider()

        for feature in features:
            st.write(f"✅ {feature}")

        st.write("")

        clicked = st.button(
            button_text,
            key=key,
            use_container_width=True,
        )

    return clicked