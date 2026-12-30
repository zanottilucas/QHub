import streamlit as st
import pandas as pd

from database import connection
from components.data_table import render_data_table, show_analysis_details
from components.dialog import show_details_dialog, add_product, get_products

# Faz a conexão com o banco de dados
conn = connection.get_connection()

# Realiza a consulta
query = """
    SELECT
        s.sample_id,
        s.sample_code,
        COALESCE(
            p.product_name,
            'Não cadastrado (ID ' || s.product_id || ')'
        ) AS product,
        s.batch_id,
        s.sample_type,
        s.status,
        s.created_at,
        s.sector
    FROM samples AS s
    LEFT JOIN products AS p ON p.product_id = s.product_id
    ORDER BY s.sample_id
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


# Barra de filtros
with st.container(horizontal=True, vertical_alignment="center", horizontal_alignment="right"):
    def create_sample():
        product = st.text_input("Produto")

    with st.popover("Filtros", icon=":material/tune:", type="primary"):

        selected_sectors = st.pills(
            "Setores",
            options=sorted(df["sector"].dropna().unique().tolist()),
            selection_mode="multi",
            key="filter_sectors",
            help="Deixe vazio para incluir todos os setores."
        )

        selected_status = st.pills(
            "Status",
            options=sorted(df["status"].dropna().unique().tolist()),
            selection_mode="multi",
            key="filter_status",
            help="Deixe vazio para incluir todos os status."
        )

        st.caption(":material/emoji_objects: Dica: É possível selecionar mais de um filtro simultâneo.")

    menu_samples = st.menu_button("",
                                  icon=":material/more_vert:",
                                  options=[":material/add: Adicionar Amostra",
                                           ":material/settings: Gerenciar Produto"],
                                           key="action_menu_samples",
                                           type="tertiary",
                                    )

    if menu_samples == ":material/settings: Gerenciar Produto":
        add_product(conn=conn)


# Aplicação dos filtros
if selected_sectors:
    df = df[df["sector"].isin(selected_sectors)]

if selected_status:
    df = df[df["status"].isin(selected_status)]

# Criar um "badge" nos status da tabela
STATUS_COLORS = {
    "Aprovada": "green",
    "Em análise": "blue",
    "Pendente": "violet",
    "Reprovada": "red",
    "Cancelada": "gray",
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
        ),
        "status": st.column_config.MultiselectColumn(
        "Status",
        options=list(STATUS_COLORS),
        color=list(STATUS_COLORS.values()),
        ),
    },
    action_column="Ação",
    key="samples"
)

# Abre o diálogo
if selected_id is not None:

    def sample_details():
        sample = df.loc[selected_id]

        st.markdown(f"# {sample["product"]} :small[:grey[*Butilbrometo de Escopolamina 10 mg*]]")
        st.divider(gap="xxsmall")
        st.subheader(f":material/identity_platform: {sample["sample_code"]}")
        with st.container(horizontal=True, vertical_alignment="center"): # Se eu quiser colocar mais badges um do lado do outro
            if sample['status'] == "Aprovada":
                st.badge("Aprovada", color="green", icon=":material/check:")
            elif sample['status'] == "Em análise":
                st.badge("Em análise", color="blue", icon=":material/lab_research:")
            elif sample['status'] == "Pendente":
                st.badge("Pendente", color="violet", icon=":material/pending:")
            elif sample['status'] == "Reprovada":
                st.badge("Reprovada", color="red", icon=":material/block:")
            elif sample['status'] == "Cancelada":
                st.badge("Cancelada", color="gray", icon=":material/science_off:")
            st.write(f"**:material/distance: Setor:** {sample['sector']}")
            st.write(f":material/labs: **Tipo:** {sample['sample_type']}")

        users_info, analysis_info = show_analysis_details() # AQUI É UM PLACEHOLDER, FUTURAMENTE FAZER ELE FUNCIONAL

        users_details = st.table(
        users_info,
        border="horizontal",
        )

        st.write("Resultados")
        analysis_details = st.table(
            analysis_info,
            border="horizontal",
        )

    show_details_dialog(
        "Detalhes da Amostra",
        sample_details,
        position="right"
    )

# df_teste = get_products(conn=conn) #PARA DEBUG REMOVER DEPOIS!!!
# st.dataframe(df_teste) #AQUI TAMBÉM
