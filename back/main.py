from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Trip Choice API")


class TravelRequest(BaseModel):
    period: str
    budget: str
    dislike: str
    mood: str


@app.get("/")
def root():
    return {"message": "Trip Choice API is running"}


@app.post("/recommend")
def recommend_travel(data: TravelRequest):

    if data.dislike == "사람 많은 곳":
        place = "담양"
        reason = "조용한 자연 중심 여행을 즐기기 좋습니다."
        course = "죽녹원 → 메타세쿼이아길 → 관방제림"
        estimated_budget = "15~25만원"
        tip = "평일 방문 추천"

    elif data.dislike == "비싼 물가":
        place = "전주"
        reason = "합리적인 비용으로 맛집과 관광을 즐길 수 있습니다."
        course = "전주한옥마을 → 경기전 → 남부시장"
        estimated_budget = "10~20만원"
        tip = "숙소는 외곽 추천"

    elif data.dislike == "장거리 이동":
        place = "춘천"
        reason = "접근성이 좋아 부담이 적습니다."
        course = "소양강 → 닭갈비 골목 → 의암호"
        estimated_budget = "10~18만원"
        tip = "ITX 이용 추천"

    elif data.dislike == "더운 날씨":
        place = "평창"
        reason = "여름에도 비교적 시원합니다."
        course = "양떼목장 → 월정사 → 오대산"
        estimated_budget = "20~30만원"
        tip = "겉옷 챙기기"

    else:
        place = "강릉"
        reason = "여유로운 여행에 적합합니다."
        course = "안목해변 → 카페거리 → 경포호"
        estimated_budget = "20~30만원"
        tip = "바다 근처 산책 추천"

    return {
        "place": place,
        "reason": reason,
        "course": course,
        "estimated_budget": estimated_budget,
        "tip": tip
    }