import streamlit as st

def show_details_dialog(title, content):
    """
    Exibe um diálogo genérico de detalhes.
    """

    @st.dialog(
        title,
        position="right",
        width="large"
    )
    def dialog():
        content()

    dialog()