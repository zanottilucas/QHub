import streamlit as st
import sqlite3
import pandas as pd
import time

def show_details_dialog(title, content, position):
    """
    Exibe um diálogo genérico de detalhes no dataframe.
    """

    @st.dialog(
        title,
        position=position,
        width="medium"
    )
    def dialog():
        content()

    dialog()

def create_product( # ADICIONAR CAS PARA INTEGRAR COM A API DO PUBCHEM
    conn,
    product_name,
    product_code=None,
    active_ingredient=None,
    strength=None,
    pharmaceutical_form=None
):
    cursor = conn.execute("""
        INSERT INTO products (
            product_code,
            product_name,
            active_ingredient,
            strength,
            pharmaceutical_form
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        product_code,
        product_name,
        active_ingredient,
        strength,
        pharmaceutical_form
    ))

    conn.commit()
    return cursor.lastrowid

@st.dialog("Gerenciar Produto", icon=":material/settings:")
def add_product(conn):
    with st.form("product_form", border=False):

        product_name = st.text_input("Nome do produto")
        product_code = st.text_input("Código do produto")
        active_ingredient = st.text_input("Princípio ativo")
        strength = st.text_input("Concentração")
        pharmaceutical_form = st.selectbox(
            "Forma farmacêutica",
            [
                "Comprimido",
                "Cápsula",
                "Solução",
                "Suspensão",
                "Pó",
                "Injetável",
                "Outro"
            ]
        )
        with st.container(horizontal_alignment="right"):
            submitted = st.form_submit_button(
                ":material/box_add: Cadastrar",
                type="primary"
            )

        if submitted:
            if not product_name.strip():
                st.error("Informe o nome do produto.")

            else:
                try:
                    product_id = create_product(
                        conn=conn,
                        product_name=product_name.strip(),
                        product_code=product_code.strip() or None,
                        active_ingredient=active_ingredient.strip() or None,
                        strength=strength.strip() or None,
                        pharmaceutical_form=pharmaceutical_form
                    )
                    st.toast(
                        f"🎉 Produto cadastrado! ID: {product_id}"
                    )
                    time.sleep(1)
                    st.rerun()

                except sqlite3.IntegrityError:
                    st.error("Este código de produto já está cadastrado.")

def get_products(conn): #PARA DEBUG, REMOVER DEPOIS!!!!
    query = """
        SELECT
            product_id,
            product_code,
            product_name,
            active_ingredient,
            strength,
            pharmaceutical_form,
            is_active
        FROM products
        ORDER BY product_id
    """

    return pd.read_sql_query(query, conn)