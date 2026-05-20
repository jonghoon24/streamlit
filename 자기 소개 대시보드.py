import streamlit as st

st.title("👋 자기소개 대시보드")

with st.sidebar:
    st.header("김코드잇")
    st.text("데이터를 좋아하는 개발자")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("사용 언어", "5개")
with col2:
    st.metric("프로젝트", "12개")
with col3:
    st.metric("경력", "3년차")

st.divider()

tab1, tab2, tab3 = st.tabs(["기술 스택", "프로젝트", "취미"])

with tab1:
    st.subheader("기술 스택")
    with st.expander("Python"):
        st.write("데이터 분석, 웹 개발, 자동화 스크립트 작성에 주로 사용합니다.")
    with st.expander("Streamlit"):
        st.write("데이터 시각화 대시보드와 프로토타입 제작에 활용하고 있습니다.")
    with st.expander("SQL"):
        st.write("데이터 조회 및 가공에 사용합니다.")

with tab2:
    st.subheader("프로젝트")
    st.write("- 점심 메뉴 추천 서비스 (Streamlit)")
    st.write("- 매출 분석 대시보드 (Streamlit + Pandas)")
    st.write("- 날씨 알리미 봇 (Python)")

with tab3:
    st.subheader("취미")
    st.write("- 독서")
    st.write("- 러닝")
    st.write("- 요리")