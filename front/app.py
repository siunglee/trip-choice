import streamlit as st
import requests

st.set_page_config(
    page_title="Trip Choice",
    page_icon="✈️"
)

st.title("✈️ Trip Choice")
st.subheader("후회 없는 여행지 추천기")

period = st.selectbox(
    "여행 기간",
    ["당일치기", "1박 2일", "2박 3일 이상"]
)

budget = st.selectbox(
    "예산",
    ["10만원 이하", "30만원 이하", "50만원 이하", "50만원 이상"]
)

dislike = st.selectbox(
    "여행에서 가장 피하고 싶은 것",
    ["사람 많은 곳", "비싼 물가", "장거리 이동", "더운 날씨", "빡센 일정"]
)

mood = st.selectbox(
    "원하는 여행 분위기",
    ["힐링", "맛집", "바다", "역사문화", "액티비티"]
)

if st.button("추천 받기"):

    data = {
        "period": period,
        "budget": budget,
        "dislike": dislike,
        "mood": mood
    }

    response = requests.post(
        "http://back:8000/recommend",
        json=data
    )

    result = response.json()

    st.success("추천 결과")

    st.write("📍 추천 여행지 :", result["place"])
    st.write("📝 추천 이유 :", result["reason"])
    st.write("🗺️ 추천 코스 :", result["course"])
    st.write("💰 예상 예산 :", result["estimated_budget"])
    st.write("💡 여행 팁 :", result["tip"])