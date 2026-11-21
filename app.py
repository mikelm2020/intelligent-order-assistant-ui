import streamlit as st

from config.settings import API_BASE_URL
from utils.session import initialize_session_state

st.set_page_config(
    page_title="Intelligent Order Assistant",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)


def main():
    initialize_session_state(st.session_state)

    st.title("Intelligent Order Assistant")

    st.caption("Plataforma inteligente para la gestión de pedidos")

    st.success("Frontend iniciado correctamente")

    st.subheader("Configuración")

    st.write(f"Backend configurado: {API_BASE_URL}")

    st.info(
        "La autenticación y los módulos funcionales "
        "se implementarán en las siguientes etapas."
    )


if __name__ == "__main__":
    main()
