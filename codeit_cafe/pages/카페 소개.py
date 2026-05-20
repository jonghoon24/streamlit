import streamlit as st

st.set_page_config(page_title="카페 소개", page_icon="☕", layout="centered")

st.title("☕ 카페 소개")

st.image("https://images.unsplash.com/photo-1509042239860-f550ce710b93")

st.header("우리 카페는요")
st.text("""
저희 카페는 신선한 원두와 편안한 공간을 제공하는 것을 목표로 합니다.  
도심 속에서 잠시 쉬어갈 수 있는 따뜻한 공간을 만들고 있습니다.
""")

st.header("운영 시간")
st.text("""
- 평일: 08:00 ~ 21:00  
- 주말: 10:00 ~ 22:00  
""")

st.header("위치")
st.text("서울 어딘가 좋은 곳 ☺️")

st.header("카페 특징")
st.text("""
- 🌿 직접 로스팅한 원두 사용  
- 🪑 넓고 쾌적한 좌석  
- 📶 무료 와이파이 제공  
- 🔌 콘센트 좌석 완비  
""")

st.info("편하게 방문하셔서 여유를 즐겨보세요 ☕")