import streamlit as st

st.set_page_config(page_title="기분 색상 웹앱", layout="centered")

st.title("🎨 오늘의 기분 색상 웹앱")

# 기분 선택
mood = st.selectbox(
    "오늘 기분을 선택하세요!",
    ["😊 행복함", "😢 슬픔", "😡 화남", "😌 평온함", "🤔 생각 많음"]
)

# 기분에 따른 색 지정
mood_colors = {
    "😊 행복함": "#FFE066",   # 노란색
    "😢 슬픔": "#74C0FC",     # 파란색
    "😡 화남": "#FF6B6B",     # 빨간색
    "😌 평온함": "#B2F2BB",   # 연녹색
    "🤔 생각 많음": "#CED4DA"  # 회색
}

color = mood_colors[mood]

# CSS로 배경색 바꾸기
st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {color};
    }}
    </style>
    """,
    unsafe_allow_html=True
)

st.write(f"### 현재 기분: {mood}")
st.write(f"배경색이 **{mood}**에 맞게 변경되었습니다!")

