import streamlit as st

st.set_page_config(page_title="카페 코드잇", page_icon="☕", layout="centered")

st.title("📋 카페 메뉴")

col1, col2, col3 = st.columns(3)

# ☕ 커피 메뉴
with col1:
    st.header("☕ 커피")
    st.table([
        {"메뉴": "아메리카노", "가격": 4000},
        {"메뉴": "카페라떼", "가격": 4500},
        {"메뉴": "카푸치노", "가격": 4500},
    ])

# 🥤 음료 메뉴
with col2:
    st.header("🥤 음료")
    st.table([
        {"메뉴": "아이스티", "가격": 3500},
        {"메뉴": "레몬에이드", "가격": 5000},
        {"메뉴": "자몽에이드", "가격": 5000},
    ])

# 🍰 디저트 메뉴
with col3:
    st.header("🍰 디저트")
    st.table([
        {"메뉴": "치즈케이크", "가격": 6000},
        {"메뉴": "초코케이크", "가격": 6500},
        {"메뉴": "마카롱", "가격": 2500},
    ])