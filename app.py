import base64
import mimetypes
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# Configuração da página para visual limpo no celular e no computador
st.set_page_config(
    page_title="Nosso Céu de 2027 ✨",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).parent
HTML_PATH = BASE_DIR / "index.html"


def file_to_data_uri(candidates: list[str]) -> str:
    """Procura arquivos opcionais (foto ou música) na pasta e converte em Data URI."""
    for filename in candidates:
        path = BASE_DIR / filename
        if path.exists() and path.is_file():
            mime, _ = mimetypes.guess_type(str(path))
            if not mime:
                mime = "application/octet-stream"
            encoded = base64.b64encode(path.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{encoded}"
    return ""


@st.cache_data(show_spinner=False)
def load_app_html() -> str:
    html = HTML_PATH.read_text(encoding="utf-8")

    # Suporte automático caso você adicione uma foto ou música na pasta do projeto
    photo_uri = file_to_data_uri([
        "foto.jpg", "foto.jpeg", "foto.png", "foto.webp",
        "photo.jpg", "photo.jpeg", "photo.png", "photo.webp",
    ])
    audio_uri = file_to_data_uri([
        "musica.mp3", "musica.m4a", "musica.ogg", "musica.wav",
        "music.mp3", "music.m4a", "music.ogg", "music.wav",
    ])

    html = html.replace("__CUSTOM_PHOTO_URL__", photo_uri)
    html = html.replace("__CUSTOM_AUDIO_URL__", audio_uri)
    return html


# CSS para esconder toda a interface padrão do Streamlit e deixar o app 100% tela cheia no mobile
st.markdown(
    """
    <style>
      #MainMenu,
      header,
      footer,
      [data-testid="stHeader"],
      [data-testid="stToolbar"],
      [data-testid="stDecoration"],
      [data-testid="stStatusWidget"],
      [data-testid="stSidebar"] {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
      }

      html,
      body,
      .stApp,
      [data-testid="stAppViewContainer"],
      [data-testid="stMain"],
      .main,
      .block-container {
        margin: 0 !important;
        padding: 0 !important;
        width: 100vw !important;
        max-width: 100vw !important;
        height: 100dvh !important;
        min-height: 100dvh !important;
        overflow: hidden !important;
        background: #090a0f !important;
      }

      [data-testid="stElementContainer"],
      [data-testid="stCustomComponentV1"],
      .element-container {
        margin: 0 !important;
        padding: 0 !important;
        width: 100vw !important;
        height: 100dvh !important;
      }

      iframe {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100dvh !important;
        border: none !important;
        margin: 0 !important;
        padding: 0 !important;
        display: block !important;
        z-index: 999999 !important;
        background: #090a0f !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(load_app_html(), height=900, scrolling=False)
