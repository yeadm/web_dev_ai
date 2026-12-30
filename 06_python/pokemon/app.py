import requests
import streamlit as st

API_URL = "http://localhost:8000"

st.title("포켓몬 도감")

# 이름으로 찾기 : 버튼을 누를 때 한 번에 보내려고 폼으로 묶음
with st.form("search"):
    name_ko = st.text_input("포켓몬 이름", value=st.session_state.get("name_ko", ""))
    submitted = st.form_submit_button("찾기")

if submitted:
    st.session_state["name_ko"] = name_ko.strip()

if "name_ko" not in st.session_state or st.session_state["name_ko"] == "":
    st.info("포켓몬 이름을 입력하고 찾기를 눌러 주세요 (예 : 피카츄, 꼬부기)")
    st.stop()

try:
    response = requests.get(f"{API_URL}/pokemon/{st.session_state['name_ko']}")
except requests.exceptions.ConnectionError:
    st.error("서버가 꺼져 있어요. 터미널 1에서 uv run uvicorn main:app --reload 를 켜 주세요")
    st.stop()

if response.status_code == 404:
    st.warning(f"{st.session_state['name_ko']} : 도감에 없는 포켓몬이에요")
    del st.session_state["name_ko"]
    st.stop()

pokemon = response.json()

st.header(f"{pokemon['name_ko']} ({pokemon['name']})")
if pokemon.get("image"):
    st.image(pokemon["image"])
st.write(f"분류 : {pokemon.get('category') or '-'}")
st.write(pokemon.get("description") or "")
st.write(f"체력 {pokemon.get('hp')} / 공격 {pokemon.get('attack')} / 방어 {pokemon.get('defense')} / 스피드 {pokemon.get('speed')}")

if st.button("대화하기"):
    st.switch_page("pages/4_대화하기.py")
