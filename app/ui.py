"""Chat web simples. Rodar com: streamlit run app/ui.py"""

from __future__ import annotations

import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st  # noqa: E402
from langfuse import get_client  # noqa: E402

from app.agent import Barco, Wind  # noqa: E402
from app.config import FIXTURES  # noqa: E402

st.set_page_config(page_title="Wind", page_icon="⛵")
st.title("⛵ Wind")
st.caption("Material de estudo. Não substitui carta náutica, Avisos aos Navegantes e previsão oficial.")

with st.sidebar:
    st.header("Barco")
    nome = st.text_input("Nome", "Meu barco")
    tipo = st.selectbox("Tipo", ["veleiro monocasco", "catamarã", "veleiro com bolina retrátil"])
    pes = st.number_input("Comprimento (pés)", 16.0, 80.0, 30.0)
    calado = st.number_input("Calado (m)", 0.3, 4.0, 1.6, step=0.1)
    cenarios = sorted(p.stem for p in (FIXTURES / "previsoes").glob("*.json"))
    cenario = st.selectbox("Cenário de previsão gravada", cenarios)
    if st.button("Nova conversa"):
        st.session_state.clear()

if "session_id" not in st.session_state:
    st.session_state.session_id = f"ui-{uuid.uuid4().hex[:12]}"
    st.session_state.historico = []
    st.session_state.mensagens = []
    st.session_state.wind = Wind()

for m in st.session_state.mensagens:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if m.get("trace_id"):
            col1, col2 = st.columns(8)[:2]
            if col1.button("👍", key=f"up-{m['trace_id']}"):
                get_client().create_score(trace_id=m["trace_id"], name="satisfacao", value=1, data_type="BOOLEAN")
            if col2.button("👎", key=f"down-{m['trace_id']}"):
                get_client().create_score(trace_id=m["trace_id"], name="satisfacao", value=0, data_type="BOOLEAN")

if pergunta := st.chat_input("Para onde vamos?"):
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.spinner("Consultando previsão e base..."):
        turno = st.session_state.wind.responder(
            st.session_state.historico, pergunta, Barco(nome, tipo, pes, calado),
            session_id=st.session_state.session_id, cenario=cenario, tags=["ui"],
        )
    get_client().flush()
    st.session_state.mensagens.append({"role": "assistant", "content": turno.resposta, "trace_id": turno.trace_id})
    st.rerun()
