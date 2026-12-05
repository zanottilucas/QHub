import streamlit as st

st.set_page_config(page_title="QHub", page_icon="static/qhub-icon-color.svg", layout="wide")

page = st.navigation([st.Page("pages/home.py", title="Home", icon=":material/home:", default=True),
                      st.Page("pages/amostras.py", title="Amostras", icon=":material/pill:")],
                      position="sidebar")

st.logo(
    "static/qhub-horizontal-color.svg", icon_image="static/qhub-icon-color.svg", size="large"
)

st.title(page.title, icon=page.icon, anchor=False)

page.run()