from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="출퇴근 기록", page_icon="🕘", layout="centered")

# Streamlit 기본 여백을 줄여 HTML 화면이 꽉 차게 보이도록 한다
st.markdown(
    "<style>.block-container{padding-top:1rem;padding-bottom:1rem}"
    "header[data-testid='stHeader']{height:0}</style>",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "attendance.html").read_text(encoding="utf-8")

# 기록은 각자 브라우저의 localStorage에 저장된다 (서버에 저장되지 않음)
components.html(html, height=2600, scrolling=True)
