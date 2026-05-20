import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="카페 매출 대시보드", layout="wide")

st.title("☕ 카페 매출 대시보드")
st.write("월별 메뉴 판매 데이터를 확인해 보세요")

MENU_BASE = {
    "아메리카노": 240,
    "라떼": 170,
    "바닐라라떼": 130,
    "초코": 110,
    "녹차": 100,
    "딸기스무디": 90,
}
MENUS = list(MENU_BASE.keys())
MONTHS = [f"{m}월" for m in range(1, 13)]

@st.cache_data
def load_data():
    rng = np.random.default_rng(seed=42)
    rows = []
    for menu, base in MENU_BASE.items():
        for i, month in enumerate(MONTHS):
            seasonal = 30 * np.sin((i - 3) * np.pi / 6)
            noise = rng.integers(-20, 30)
            sales = max(int(base + seasonal + noise), 10)
            rows.append({"월": month, "메뉴": menu, "판매량": sales})
    return pd.DataFrame(rows)

df = load_data()

start_month, end_month = st.slider(
    "기간 선택",
    min_value=1,
    max_value=12,
    value=(1, 12),
    format="%d월",
)

selected_months = [f"{m}월" for m in range(start_month, end_month + 1)]
filtered = df[df["월"].isin(selected_months)]

col1, col2, col3 = st.columns(3)
col1.metric("총 판매량", f"{filtered['판매량'].sum():,} 잔")
col2.metric("월 평균", f"{int(filtered.groupby('월')['판매량'].sum().mean()):,} 잔")
top_menu = filtered.groupby("메뉴")["판매량"].sum().idxmax()
col3.metric("최고 인기 메뉴", top_menu)

left, right = st.columns(2)

with left:
    st.subheader("📈 월별 판매 추이")
    trend = filtered.pivot_table(index="월", columns="메뉴", values="판매량", aggfunc="sum")
    trend = trend.reindex(selected_months)
    st.line_chart(trend)

with right:
    st.subheader("📊 메뉴별 총 판매량")
    by_menu = filtered.groupby("메뉴")["판매량"].sum().sort_values(ascending=False)
    st.bar_chart(by_menu)
