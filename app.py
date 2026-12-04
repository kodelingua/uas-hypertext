from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="ROBLOX KODE OBBY! - Game Kuis UAS Hypertext",
    page_icon="🧱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Tampilan penuh dan bersih agar game 3D nyaman dimainkan
st.markdown(
    """
    <style>
      .block-container { padding: 0.4rem 0.6rem 0 0.6rem !important; max-width: 100% !important; }
      header[data-testid="stHeader"] { height: 2.2rem; background: transparent; }
      footer { visibility: hidden; }
      iframe { border-radius: 16px; }
    </style>
    """,
    unsafe_allow_html=True,
)

base = Path(__file__).parent

# Pilihan mode praktis di bagian atas (tanpa link rusak di dalam iframe)
mode = st.radio(
    "Pilih Mode Game:",
    ["🧱 Mode 3D Roblox Obby", "✨ Mode Kuis 2D Ceria"],
    horizontal=True,
    label_visibility="collapsed",
)

if mode == "🧱 Mode 3D Roblox Obby":
    html = (base / "index.html").read_text(encoding="utf-8")
    three_js = (base / "three.min.js").read_text(encoding="utf-8")
    # Sisipkan three.min.js langsung agar 3D berjalan lancar di Streamlit Cloud
    html = html.replace(
        '<script src="three.min.js"></script>',
        f"<script>{three_js}</script>",
    )
    # Sembunyikan link relatif kuis-ceria.html karena sudah ada tombol pilihan mode di atas
    html = html.replace(
        'href="kuis-ceria.html"',
        'href="#" style="display:none;"',
    )
    components.html(html, height=760, scrolling=False)
else:
    html_2d = (base / "kuis-ceria.html").read_text(encoding="utf-8")
    components.html(html_2d, height=820, scrolling=True)
