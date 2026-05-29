import streamlit as st
from google_auth_oauthlib.flow import Flow

st.title("AI Gmail Assistant")

client_config = {
    "web": {
        "client_id": st.secrets["gmail"]["client_id"],
        "client_secret": st.secrets["gmail"]["client_secret"],
        "auth_uri": st.secrets["gmail"]["auth_uri"],
        "token_uri": st.secrets["gmail"]["token_uri"],
    }
}

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]

redirect_uri = "https://gmail-assistant-lcza5eqgg9a5mjgfay8xlo.streamlit.app/"

flow = Flow.from_client_config(
    client_config,
    scopes=SCOPES,
    redirect_uri=redirect_uri
)

auth_url, _ = flow.authorization_url(
    prompt='consent'
)

st.link_button("Login with Gmail", auth_url)
