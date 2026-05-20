import random

import streamlit as st

st.set_page_config(page_title="모둠 짜기")

st.title("모둠 짜기")
st.write("인원 수와 이름을 정해서 모둠을 만들어 보세요")

EMOJIS = ["😀", "😎", "🤖", "👻", "🐱", "🐶", "🦊", "🐼", "🐯", "🦁", "🐸", "🐵", "🐧", "🐰", "🦄", "💖", "🌈", "⭐", "🔥", "🍀"]

col1, col2 = st.columns(2)

with col1:
    student_count = st.slider("학생 수", min_value=2, max_value=10, value=5)
    names = []
    for i in range(student_count):
        name = st.text_input(f"{i + 1}번째 학생", key=f"student_{i}")
        names.append(name)

with col2:
    group_count = st.slider("모둠 수", min_value=1, max_value=5, value=3)

    if st.button("모둠 만들기 🎲"):
        valid_names = [n for n in names if n.strip()]

        if len(valid_names) < group_count:
            st.warning("학생 수가 모둠 수보다 많아야 합니다.")
        else:
            shuffled = valid_names.copy()
            random.shuffle(shuffled)

            groups = [[] for _ in range(group_count)]
            for idx, name in enumerate(shuffled):
                groups[idx % group_count].append(name)

            for i, group in enumerate(groups, start=1):
                st.subheader(f"{i} 모둠")
                line = " ".join(f"{random.choice(EMOJIS)} {name}" for name in group)
                st.write(line)
