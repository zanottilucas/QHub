import streamlit as st


def _handle_table_click(index_values, button_key, selection_key):
    """
    Captura o clique no botão e armazena o ID do registro.
    """

    # Recupera o evento de clique armazenado no session_state
    click = st.session_state.get(button_key)

    if click is not None:

    # Obtém o ID do registro correspondente à linha clicada.
    # click.row retorna a posição da linha, enquanto index_values
    # contém os identificadores originais dos registros.
        selected_id = index_values[click.row]

    # Armazena o ID selecionado no session_state para que
    # a página possa recuperá-lo e abrir o diálogo correspondente.
        st.session_state[selection_key] = selected_id


def render_data_table(
    df,
    column_config=None,
    action_column=None,
    key="data_table",
    hide_index=True,
    width="stretch"
):
    """
    Renderiza uma tabela genérica com suporte a botões de ação.
    """

    table = df.copy()

    button_key = f"{key}_click"
    selection_key = f"{key}_selected"

    # Adiciona a coluna de ação
    if action_column:
        table.insert(
            0,
            action_column,
            ":material/open_in_new: Abrir"
        )

        # Configura o botão
        column_config = {
            **(column_config or {}),
            action_column: st.column_config.ButtonColumn(
                action_column,
                type="tertiary",
                pinned=True,
                key=button_key,
                on_click=_handle_table_click,
                args=(
                    table.index.tolist(),
                    button_key,
                    selection_key
                )
            )
        }

    # Renderiza a tabela
    st.dataframe(
        table,
        width=width,
        hide_index=hide_index,
        column_config=column_config,
        key=f"{key}_table"
    )

    # Recupera o ID selecionado apenas uma vez
    return st.session_state.pop(selection_key, None)

def show_analysis_details(
    executor="Lucas Zanotti",
    checker="Felipe Ribeiro",
    started_at="Dec 05, 2026",
    finished_at="Dec 12, 2026",
    doseamento="98,9%",
    dissolucao="99%",
    uniformidade_conteudo="3,6",
    produtos_degradacao="0,08%"

): # ESSE DEF É TOTALMENTE PLACEHOLDER, FUTURAMENTE FAZER ELE FUNCIONAL!!!

    users_info = {
        ":material/person: Executor": executor,
        ":material/person_check: Conferente": checker,
        ":material/calendar_month: Data de início": started_at,
        ":material/event_available: Data final": finished_at,
    }


    analysis_info = {
        ":material/water_drop: Doseamento": doseamento,
        ":material/water: Dissolução": dissolucao,
        ":material/balance: Uniformidade de Conteúdo": uniformidade_conteudo,
        ":material/water_voc: Produtos de Degradação": produtos_degradacao
    }

    return users_info, analysis_info
