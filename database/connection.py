import sqlite3
import streamlit as st
from pathlib import Path


def get_connection():
    """
    Cria e retorna uma conexão temporária com o banco de dados SQLite.

    O banco de dados é armazenado exclusivamente na memória RAM
    e isolado por sessão utilizando st.session_state.
    """

    if "db_connection" not in st.session_state:

        # Caminho do banco SQLite original
        db_path = Path(__file__).resolve().parent / "database.db"

        # Abre o banco original
        disk_conn = sqlite3.connect(db_path)

        # Cria um banco temporário na RAM
        memory_conn = sqlite3.connect(
            ":memory:",
            check_same_thread=False
        )

        # Copia toda a estrutura e os dados para a memória
        disk_conn.backup(memory_conn)

        # Fecha a conexão com o arquivo original
        disk_conn.close()

        # Permite acessar as colunas pelo nome
        memory_conn.row_factory = sqlite3.Row

        # Guarda a conexão temporária na sessão do usuário
        st.session_state.db_connection = memory_conn

    return st.session_state.db_connection
