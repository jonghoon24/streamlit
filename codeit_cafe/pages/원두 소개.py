import streamlit as st

st.set_page_config(page_title="원두 소개", page_icon="🌱", layout="wide")

st.title("🌱 원두 소개")

st.write("저희 카페에서는 다양한 산지의 원두를 사용하고 있습니다.")

# 원두 1
with st.expander("에티오피아 예가체프"):
    st.subheader("특징")
    st.text("""
    꽃향기와 과일향이 어우러진 산뜻한 맛이 특징입니다.  
    산미가 밝고 깔끔한 후미를 느낄 수 있습니다.
    """)

    st.subheader("추천 메뉴")
    st.text("- 핸드드립\n- 아이스 아메리카노")

# 원두 2
with st.expander("콜롬비아 수프리모"):
    st.subheader("특징")
    st.text("""
    부드러운 바디감과 고소한 풍미가 특징입니다.  
    누구나 부담 없이 즐길 수 있는 밸런스 좋은 원두입니다.
    """)

    st.subheader("추천 메뉴")
    st.text("- 카페라떼\n- 카푸치노")

# 원두 3
with st.expander("브라질 산토스"):
    st.subheader("특징")
    st.text("""
    초콜릿 같은 달콤함과 낮은 산미가 특징입니다.  
    진하고 안정적인 맛을 제공합니다.
    """)

    st.subheader("추천 메뉴")
    st.text("- 에스프레소")

st.success("원두는 시즌에 따라 변경될 수 있습니다 ☕")