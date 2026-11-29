import httpx
import streamlit as st

from api.client import APIClient
from config.settings import API_BASE_URL
from services.auth import AuthService
from utils.authentication import (
    authenticate_user,
    get_authentication_error_message,
)


def render_login_page():
    st.title("Iniciar sesión")

    st.text_input(
        "API Key",
        key="api_key_input",
        type="password",
    )

    if st.button("Iniciar sesión"):
        api_key = st.session_state.api_key_input

        if not api_key.strip():
            st.warning("Por favor, introduce tu API Key.")
        else:
            try:
                with APIClient(API_BASE_URL) as api_client:
                    auth_service = AuthService(api_client)

                    authenticate_user(
                        auth_service,
                        st.session_state,
                        api_key,
                    )
            except (
                httpx.HTTPStatusError,
                httpx.ConnectError,
                httpx.TimeoutException,
            ) as error:
                st.error(get_authentication_error_message(error))


render_login_page()
