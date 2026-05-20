import streamlit as st

col1, col2, col3 = st.columns(3, border=True)

with col1:
    with st.container(border=True):
        st.subheader("김치찌개")
        st.write("가격: 8,000원")
        st.write("종류: 한식")
        st.write("밥, 김치찌개, 반찬 3종이 포함된 점심 백반의 정석입니다.")

with col2:
    with st.container(border=True):
        st.subheader("짜장면")
        st.write("가격: 7,000원")
        st.write("종류: 중식")
        st.write("빠르게 나오고 빠르게 먹을 수 있는 한 그릇입니다.")

with col3:
    with st.container(border=True):
        st.subheader("돈카츠")
        st.write("가격: 11,000원")
        st.write("종류: 일식")
        st.write("바삭한 튀김에 소스를 찍어 밥과 함께 먹습니다.")