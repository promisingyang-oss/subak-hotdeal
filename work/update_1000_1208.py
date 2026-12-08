#!/usr/bin/env python3
# 2026-12-08 10:00 회차 업데이트
import json, re, copy

P = "deals.json"
d = json.load(open(P, encoding="utf-8"))

CHECKED = "2026-12-08 10:09"

verified = [
 "new-20261206-01","new-20261205-04","new-20261203-01","new-20261202-09","new-20261202-05",
 "new-20261202-02","new-20261201-07","new-20261201-03","new-20261201-05","new-20261130-18",
 "new-20261130-11","new-20261130-13","new-20261130-15","new-20261130-16","new-20261130-10",
 "new-20261130-09","new-20261130-07","new-20261130-04","new-20261204-02","new-20261203-08",
 "new-20261129-32","new-20261129-29","new-20261129-18","ohou-new-13","ohou-new-12",
]

# 배송/표기 갱신치 (확인한 실제 페이지 표기)
cond = {
 "new-20261206-01": "무료배송 · 2kg/4kg 선택 · 11:00 결제 시 오늘 출발 · 12/11(금) 이내 도착 80% · 리뷰 187",
 "new-20261205-04": "무료배송(한진) · 4컬러 · 12/9(수) 출발 예정 · 12/10(목) 도착 확률 93%",
 "new-20261203-01": "무료배송 · 1kg 2팩 · 12:00 결제 시 오늘 출발 · 12/10(목) 이내 도착 92% · 리뷰 73",
 "new-20261202-05": "무료배송 · 70매 20팩(1,400매) · 내일(수) 12/9 도착 · 상품평 756",
 "new-20261202-02": "무료배송 · 화이트 1개 · 내일(수) 12/9 도착 · 상품평 1,468",
 "new-20261201-07": "1,500원 최대 적립 · 후기 20개 · 무신사 단독 특가",
 "new-20261201-03": "무료배송 · 아동 웰론 롱패딩 · 내일(수) 12/9 도착 · 상품평 310",
 "new-20261201-05": "무료배송 · 230g 10개 · 모레(목) 12/10 도착 · 상품평 1,174",
 "new-20261130-18": "로켓프레시 · 1kg · 오늘(화) 20시 전 도착 · 상품평 60,074",
 "new-20261130-11": "무료배송 · 4팩 · 14:00 결제 시 오늘 출발 · 내일(수) 이내 도착",
 "new-20261130-13": "무료배송 · 200ml 6종 12개 · 내일(수) 12/9 도착 · 상품평 184",
 "new-20261130-15": "와우 15,150원(일반 15,890원) · 120g 2세트(8봉) · 내일(수) 도착 · 상품평 1,978",
 "new-20261130-16": "와우 29,610원(일반 32,900원) · 17~19호 · 무료배송 · 내일(수) 도착 · 상품평 232",
 "new-20261130-10": "와우쿠폰 23,810원(일반 23,820원) · 보아털 안감 · 무료배송 · 내일(수) 도착 · 상품평 2,827",
 "new-20261130-09": "와우 17,420원(일반 17,960원) · 200ml 1세트 · 내일(수) 도착 · 상품평 2,519",
 "new-20261130-07": "무료배송(1.5만원 이상) · 20개입 · 내일(수) 12/9 도착보장",
 "new-20261130-04": "무료배송(CJ) · 5kg 중대과(L-2L) · 모레(목) 12/10 도착 · 상품평 75,168",
 "new-20261204-02": "무료배송 · 3종 총 3봉 · 12:00 결제 시 오늘 출발 · 내일(수) 이내 도착",
 "new-20261203-08": "무료배송 · 1단계 800g 6개 · 내일(수) 12/9 도착 · 상품평 69,619",
 "new-20261129-32": "무료배송(CJ) · 1.4kg 2봉 · 오늘출발(11시 전) · 12/9(수) 도착 확률 97%",
 "new-20261129-29": "무료배송 · 350ml 20개 · 11:00 결제 시 오늘 출발 · 12/10(목) 이내 도착 83%",
 "new-20261129-18": "무료배송 · 필터 21개 포함 · 12:00 결제 시 오늘 출발 · 12/10(목) 이내 도착 93%",
 "ohou-new-13": "무료배송 · 900g 2개 · 12/14(월) 이내 도착 92%",
 "ohou-new-12": "배송 3,500원 선결제 · 주문제작 · 12/10(목) 이내 도착 99%",
}

by = {x["id"]: x for x in d["deals"]}
for i in verified:
    x = by[i]
    x["checked"] = CHECKED
    if i in cond:
        x["condition"] = cond[i]
    if i == "new-20261202-09":
        x["sourceNote"] = x["sourceNote"] + " · 2026-12-08 10:09 재확인(**15,430원·42%**로 1,550원 인상, 100g당 309원 → 같은 카테고리 새 특가로 교체)"
    else:
        x["sourceNote"] = x["sourceNote"] + " · 2026-12-08 10:09 재확인(가격 유지)"

# 교체: new-20261202-09(감귤 5kg 13,880 → 15,430) → new-20261208-3(감귤 10kg 8,910)
new_deal = {
 "id": "new-20261208-3",
 "name": "[한정특가] 산지직송 제주 노지 감귤 중대과(L-2L) 10kg 1박스",
 "brand": "제주땡큐베리팜",
 "price": 8910,
 "was": 42000,
 "disc": 78,
 "unitLabel": "100g당",
 "unitValue": 89,
 "unitBase": 10000,
 "unitWord": "g",
 "badges": ["무료배송"],
 "condition": "무료배송(CJ) · 10kg 중대과(L-2L) 1박스 · 상품평 5,013 · 토요일 12/12 도착 예정",
 "source": "쿠팡",
 "sourceNote": "78% 할인(정가 42,000원, 와우 8,820원·79%) · 100g당 89원 · 상품평 5,013(4,000명 이상 만족) · 판매자 제주땡큐베리팜 평가 77% · 무료배송 CJ대한통운 · 12/12(토) 도착 예정 · 2026-12-08 10:07 확인",
 "checked": "2026-12-08 10:07",
 "url": "https://www.coupang.com/vp/products/9785624195",
 "refUrl": "",
 "note": "제주 노지 감귤 중대과 10kg, 8,910원(78%, 100g당 89원). 교체사유: 기존 [핫딜초특가] 감귤 5kg이 13,880원(48%) → 15,430원(42%)으로 1,550원 인상(100g당 309원)되어 같은 카테고리 더 센 특가로 교체.",
 "ages": ["family", "kids"],
 "cat": "과일·채소",
 "emoji": "🍊",
 "image": "https://thumbnail.coupangcdn.com/thumbnails/remote/640x640ex/image/vendor_inventory/15ca/6bc8ac5b788a433cb1121d8dc6b5d4accbcd7d31339113984b4b7c809266.png",
 "addedAt": "2026-12-08T10:07:00+09:00",
}
idx = [n for n, x in enumerate(d["deals"]) if x["id"] == "new-20261202-09"][0]
d["deals"][idx] = new_deal
print("교체 완료: index", idx)

# ---------- 라이브 ----------
remove_ids = ["lv-20261208-101", "lv-20261208-40", "lv-20261208-45", "lv-20261208-102",
              "lv-20261208-95", "lv-20261208-104", "lv-20261208-110", "lv-20261208-111"]
before = len(d["lives"])
d["lives"] = [x for x in d["lives"] if x["id"] not in remove_ids]
print("라이브 제거:", before, "->", len(d["lives"]))

new_lives = [
 {
  "id": "lv-20261208-119",
  "date": "2026-12-08",
  "time": "11:00",
  "platform": "네이버 쇼핑라이브",
  "title": "홀리데이 선물부터 홈파티까지! 제주 성이시돌 목장으로 연말 준비🎄",
  "tag": "🎁연말 간식🎁",
  "note": "제주 성이시돌 목장 우유스틱 홀리데이 에디션 340g 15,600원 → 11,900원(23%) · 무료배송 · 유기농 멸균우유 140ml 24개 27,900원",
  "url": "https://shoppinglive.naver.com/livebridge/2106368",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMDFfMjc3/MDAxNzk2MTExNzY1NjE5.HaRqTSa_-yFl-AKy3_APEaURNJ2evA6nYfsFwC4B8SYg.6tCVloNP2lAGqYrGFJkhX4hwpmS5KUW1720gfQZjfE4g.JPEG/image.jpg?type=w600_q90",
 },
 {
  "id": "lv-20261214-10",
  "date": "2026-12-14",
  "time": "19:00",
  "platform": "네이버 쇼핑라이브",
  "title": "Holiday Light On! 뚜레쥬르 네이버 첫 쇼라이브 with성영",
  "tag": "🎄크리스마스 케이크🎄",
  "note": "뚜레쥬르 홀리데이 케이크 10종(스트로베리 퀸·블랙 퀸·첫눈에 반했곰·홀리데이 트리·트윙클 눈꽃 리스 등) 라이브 공개 · 판매예정",
  "url": "https://shoppinglive.naver.com/livebridge/2093516",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMDRfMjEg/MDAxNzk2MzY4Mzg3MzA1.WWRdHsgaQFdN5dXjt5BZlQ4ycOVeDHy1rA_t1G_C4-Yg.RMV5wrYXF1CY7ldqnzkZAyQEJ1w61965YDHB61-tb7Eg.PNG/image.png?type=w600_q90",
 },
]
d["lives"].extend(new_lives)

def k(x):
    plat = 0 if x.get("platform", "").startswith("네이버") else 1
    return (x["date"], x["time"], plat)
d["lives"].sort(key=k)

d["updatedAt"] = "2026-12-08T10:33:00+09:00"

# 검증
ids = [x["id"] for x in d["deals"]]
assert len(ids) == len(set(ids)), "deal id 중복"
assert len(d["deals"]) >= 100, "deals <100"
lids = [x["id"] for x in d["lives"]]
assert len(lids) == len(set(lids)), "live id 중복"
assert d["deals"][idx]["id"] == "new-20261208-3"
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("deals", len(d["deals"]), "lives", len(d["lives"]), "updatedAt", d["updatedAt"])
