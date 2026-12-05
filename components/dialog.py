import streamlit as st

def show_details_dialog(title, content, position):
    """
    Exibe um diálogo genérico de detalhes.
    """

    @st.dialog(
        title,
        position=position,
        width="large"
    )
    def dialog():
        content()

    dialog()