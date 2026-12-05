import streamlit as st
import pandas as pd

from database import connection
from components.data_table import render_data_table
from components.dialog import show_details_dialog

# Faz a conexão com o banco de dados
conn = connection.get_connection()

# Realiza a consulta
query = """
    SELECT *
    FROM samples
    ORDER BY sample_id
"""

# Transforma o query do SQL em dataframe
df = pd.read_sql_query(query, conn)

columns = {
    "sample_id": "ID da Amostra",
    "sample_code": "Código da Amostra",
    "product_id": "Produto",
    "batch_id": "Lote",
    "sample_type": "Tipo de Amostra",
    "status": "Status",
    "created_at": "Criado em",
    "sector": "Setor"
}

# Renderização da tabela
selected_id = render_data_table(
    df,
    column_config={
        **columns,
        "Ação": st.column_config.ButtonColumn(
            "Ação",
            type="tertiary",
            pinned=True
        )
    },
    action_column="Ação",
    key="samples"
)

# Abre o diálogo
if selected_id is not None:

    def sample_details():
        sample = df.loc[selected_id]

        st.subheader(sample["sample_code"])
        st.write(f"**Setor:** {sample['sector']}")
        st.write(f"**Tipo:** {sample['sample_type']}")
        st.write(f"**Status:** {sample['status']}")

    show_details_dialog(
        "Detalhes da Amostra",
        sample_details
    )