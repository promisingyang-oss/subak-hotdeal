#!/usr/bin/env python3
"""2026-12-17 18시 회차: deals 25건 checked/sourceNote 갱신 · 라이브 시작 지난 2건 제거 · 신규 8건 보충."""
import json, datetime, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
STAMP = NOW.strftime("%Y-%m-%d %H:%M")      # 예: 2026-12-17 18:24
SHORT = NOW.strftime("%m/%d %H:%M")         # 예: 12/17 18:24
print("now", STAMP)

P = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(P, encoding="utf-8"))
by = {x["id"]: x for x in d["deals"]}
ver = {v["id"]: v for v in json.load(open("verify25.json", encoding="utf-8"))}

# ── 1) deals 25건 재확인(전건 가격·재고 유지) ──────────────────────────
for i, v in ver.items():
    x = by[i]
    assert v["status"] == 200 and int(v["sellingPrice"]) == x["price"], i
    if x["was"]:
        assert int(v["regularPrice"]) == x["was"], i
        line = "%s 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음) → 유지" % (
            SHORT, format(x["price"], ","), format(x["was"], ","), x["disc"])
    else:
        line = "%s 재확인(오늘의집 %s원 단일가·재고 있음) → 유지" % (SHORT, format(x["price"], ","))
    assert v["isSoldOut"] == "false" and v["isBuyable"] == "true", i
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP

# ── 2) 라이브: 시작 지난 2건 제거 ───────────────────────────────────
past_ids = {"lv-20261217-228", "lv-20261217-2124888"}
before_lives = len(d["lives"])
d["lives"] = [l for l in d["lives"] if l["id"] not in past_ids]
print("lives", before_lives, "->", len(d["lives"]))

# ── 3) 라이브 신규 8건 보충 ─────────────────────────────────────────
NV = "https://shoppinglive.naver.com/livebridge/"
new_lives = [
 {"id": "lv-20261221-2096060", "date": "2026-12-21", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "[블루밍데이즈]🧣산타보다 먼저 온 크리스마스선물! 아띠빠스 홀리데이🎆",
  "tag": "블루밍데이즈 · 아기 걸음마신발 특가",
  "note": "아띠빠스 공식스토어 · 아띠빠스 아기 걸음마신발 스탠다드·프리미엄·프린세스 27,900원(44% 할인) · 방송 중 혜택가 공개",
  "url": NV + "2096060",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTZfMTk1/MDAxNzk3NDA0NDAzMTMy.uI1M-X6BHwECfdbQaH6PPAPBDWRvhzqkQunyEmhP6Mcg.nHRvY9XRKECEjnsHjhwHqUC6q6b7pncjNhYgQsxdrPkg.JPEG/image.jpg?type=w600_q90"},
 {"id": "lv-20261222-2087008", "date": "2026-12-22", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "[블루밍] 12월 연말감사제 2탄_리빙 특집!",
  "tag": "연말감사제 2탄 · 아기 클렌저·워시",
  "note": "러베 · [클렌징3종] 러베 엉덩이 클렌저 300ml 2개 + 탑투토워시 480ml 1개 36,900원 · 방송 중 혜택가 공개",
  "url": NV + "2087008",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfMTY2/MDAxNzk3NDg2Mzk5Nzk1.pnLMd8QNqPFh8l-nn2Yzllwik-0Bg10RBT27iuknU7Ag.XWmQF_SLRWkZUcTEzk5zt4nI_IYxLZAQwmBfoHJTSNMg.JPEG/image.jpg?type=w600_q90"},
 {"id": "lv-20261218-63128", "date": "2026-12-18", "time": "19:00", "platform": "카카오 쇼핑라이브",
  "title": "프리미엄 제주 고깔양배추 2kg외 [제주직송]",
  "tag": "톡채널 친구 시 추가할인",
  "note": "제주 고깔양배추 · 아삭달근한 제주 고깔 양배추 2kg 외 22,900원 · 방송 중 혜택가 공개",
  "url": "https://shoppinglive.kakao.com/live/63128",
  "image": "https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fimage%2F20261217161036_49efba3771fc402fbf88bbba9c825d97.png%3Ftype%3Dthumb%26opt%3DR1080x1080"},
 {"id": "lv-20261218-63121", "date": "2026-12-18", "time": "18:00", "platform": "카카오 쇼핑라이브",
  "title": "VSL3 연말 마지막 할인 / 키즈 오리지널 밸런스!",
  "tag": "구매왕 2명께 키즈본품 증정",
  "note": "VSL3 · 온가족 프리미엄 생유산균 냉장 프로바이오틱스 키즈/성인/임산부/비타민D 116,000원 · 방송 중 혜택가 공개",
  "url": "https://shoppinglive.kakao.com/live/63121",
  "image": "https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fimage%2F20260909163145_4ec23b5f10aa40e98d6aac09dd3e65ef.png%3Ftype%3Dthumb%26opt%3DR1080x1080"},
 {"id": "lv-20261219-62805", "date": "2026-12-19", "time": "19:00", "platform": "카카오 쇼핑라이브",
  "title": "연말연시에는 득근과 함께 / 득근파티 LIVE 파티",
  "tag": "구매왕에게 닭가슴살 50팩",
  "note": "득근파티 · 촉촉 부드러운 통살 스팀닭가슴살 24팩 6가지맛 40,900원 · 방송 중 혜택가 공개",
  "url": "https://shoppinglive.kakao.com/live/62805",
  "image": "https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fimage%2F20261208105931_879893f3eb6049edbb9bb5065034bddf.jpeg%3Ftype%3Dthumb%26opt%3DR1080x1080"},
 {"id": "lv-20261220-62771", "date": "2026-12-20", "time": "11:30", "platform": "카카오 쇼핑라이브",
  "title": "올가니카 클렌즈 마녀스프 / 저당 저칼로리 특가전!",
  "tag": "구매 금액별 사은품 증정",
  "note": "올가니카 · 타미리 프렌치 스프 토마토 200g x 5개 30,000원 · 4만원 이상 구매 시 사은품",
  "url": "https://shoppinglive.kakao.com/live/62771",
  "image": "https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fimage%2F20261207153330_bb38c591e22f41b38796f753206574f0.jpg%3Ftype%3Dthumb%26opt%3DR1080x1080"},
 {"id": "lv-20261221-62378", "date": "2026-12-21", "time": "08:30", "platform": "카카오 쇼핑라이브",
  "title": "우리가 믿는 물 제주 삼다수 / 한정판 굿즈 추첨 이벤트",
  "tag": "라이브 주문인증 이벤트",
  "note": "광동 직영 · 제주 삼다수 2L/500ml/330ml 모음전 29,600원 · 방송 중 혜택가 공개",
  "url": "https://shoppinglive.kakao.com/live/62378",
  "image": "https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fimage%2F20261211103058_ed59a0e7a82c46179996ce9be9f49255.jpg%3Ftype%3Dthumb%26opt%3DR1080x1080"},
 {"id": "lv-20261223-62676", "date": "2026-12-23", "time": "20:30", "platform": "카카오 쇼핑라이브",
  "title": "닭가슴살/저당소스/밥반찬 / ~58% 올해 마지막 특가",
  "tag": "구매인증 밥반찬/저당소스",
  "note": "피그인더가든 · 제로소스 닭가슴살 100g 6종 20팩 45,900원(~58% 할인) · 방송 중 혜택가 공개",
  "url": "https://shoppinglive.kakao.com/live/62676",
  "image": "https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fimage%2F20261210151945_4b26612bce954530b5ba5d955226b4b0.jpg%3Ftype%3Dthumb%26opt%3DR1080x1080"},
]
have_ids = {l["id"] for l in d["lives"]}
have_urls = {l["url"] for l in d["lives"]}
for nl in new_lives:
    assert nl["id"] not in have_ids and nl["url"] not in have_urls, nl["id"]
d["lives"].extend(new_lives)
d["lives"].sort(key=lambda l: (l["date"], l["time"]))
print("lives after:", len(d["lives"]))

d["updatedAt"] = NOW.isoformat(timespec="seconds")
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 검증
d2 = json.load(open(P, encoding="utf-8"))
print("deals", len(d2["deals"]), "lives", len(d2["lives"]))
print(collections.Counter(x["checked"][:16] for x in d2["deals"]))
print(collections.Counter(x["source"] for x in d2["deals"]))
past = [l for l in d2["lives"] if datetime.datetime.strptime(l["date"]+" "+l["time"], "%Y-%m-%d %H:%M").replace(tzinfo=KST) <= NOW]
print("past lives:", past)
print("no image:", [l["id"] for l in d2["lives"] if not l.get("image")])
print("dup url:", [u for u,c in collections.Counter(l["url"] for l in d2["lives"]).items() if c>1])
print("updatedAt", d2["updatedAt"])
