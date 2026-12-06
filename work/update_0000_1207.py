#!/usr/bin/env python3
# 2026-12-07 00:00 회차: 순환 26건 확인, 탑텐키즈 가격 인상 반영, 보솜이 교체(나비잠), 라이브 3건 추가
import json, sys

P = "deals.json"
d = json.load(open(P, encoding="utf-8"))
NOW = "2026-12-07 00:07"
NOWISO = "2026-12-07T00:07:00+09:00"

rechecked = {
 "new-20261206-01": "12,300원·75% 유지(49,900원·리뷰 185·무료배송·12/10(목) 이내 80%)",
 "new-20261205-04": "20,720원 쿠폰가·74%·1,290원 인상(19,430→20,720)·기존가 79,900원·무료배송 한진택배·12/8(화) 출발 예정·12/9(수) 도착 93%",
 "new-20261204-01": "67,500원·24% 유지(89,700원·리뷰 3·무료배송·12/9(수) 이내 90%)",
 "new-20261203-07": "63,920원·44% 유지(115,000원·후기 6(4.8)·2026년 12월 키즈 세트 의류 1위·브라우저 확인)",
 "new-20261203-01": "13,500원·54% 유지(29,900원·리뷰 73·무료배송·12/9(수) 이내 92%)",
 "new-20261202-08": "22,430원·55% 유지(49,800원·배송비 3,000원/6만원 이상 무료·리뷰 1)",
 "new-20261201-07": "12,900원·39% 유지(21,000원·후기 20(5.0)·브라우저 확인)",
 "new-20261201-08": "12,900원·39% 유지(21,000원·최저가 도전·후기 47(4.8)·브라우저 확인)",
 "new-20261130-19": "16,900원·34% 유지(25,800원·무료배송·스타배송 12/8(화) 도착보장)",
 "new-20261130-11": "28,900원·32% 유지(42,900원·무료배송·내일 출발·12/8(화) 이내)",
 "new-20261130-12": "47,900원·36% 유지(76,000원·무료배송·12/8(화) 이내)",
 "new-20261130-07": "23,460원 쿠폰가·31% 유지(34,000원·1.5만원 이상 무료배송·12/8(화) 도착보장)",
 "new-20261129-30": "43,500원·36% 유지(68,000원·리뷰 1,189·무료배송·12/9(수) 이내 95%)",
 "new-20261129-28": "12,900원·35% 유지(20,000원·리뷰 9,660·탄산음료 1위·12/9(수) 이내 92%)",
 "new-20261201-10": "23,900원·46% 유지(45,000원·무료배송·12/8(화) 이내)",
 "new-20261129-20": "21,900원·21% 유지(27,900원·무료배송·12/9(수) 이내 88%)",
 "new-20261129-19": "24,900원·49% 유지(49,000원·무료배송·12/9(수) 이내 90%)",
 "new-20261129-18": "82,000원·24% 유지(109,000원·리뷰 5,066·무료배송·12/9(수) 이내 93%)",
 "new-20261129-12": "13,380원·19% 유지(16,600원·무료배송·12/10(목) 출발 예정)",
 "new-20261129-06": "5,200원·20% 유지(6,500원·배송비 3,000원(3만원 이상 무료)·12/9(수) 이내 99%)",
 "new-20261129-05": "108,900원·12% 유지(125,000원·무료배송·내일 출발·12/8(화) 이내)",
 "new-20261129-02": "41,800원·47% 유지(79,800원·리뷰 4,790·무료배송·12/9(수) 이내 86%)",
 "ohou-new-01": "123,440원·29% 유지(174,000원·무료배송·12/9(수) 이내 87%)",
 "cm29-10": "23,800원 정가 유지(리뷰 103·배송비 2,500원(3만원 이상 무료))",
 "new-20261203-03": "28,320원·52% 유지(59,000원·최저가 도전·후기 40(4.7)·브라우저 확인)",
}

seen = set()
for x in d["deals"]:
    i = x["id"]
    if i in rechecked:
        seen.add(i)
        x["checked"] = NOW
        x["sourceNote"] = x["sourceNote"] + " · " + NOW + " 재확인(" + rechecked[i] + ")"
        if i == "new-20261205-04":
            x["price"] = 20720
            x["disc"] = 74
            x["condition"] = "쿠폰가 · 무료배송 · 4컬러 · 12/8(화) 출발 예정"

missing = set(rechecked) - seen
if missing:
    sys.exit("missing ids: " + str(missing))

# 보솜이 교체 → 나비잠 울트라씬듀얼핏 팬티 기저귀 1박스(6팩)
idx = next(n for n, x in enumerate(d["deals"]) if x["id"] == "new-20261202-01")
new = {
 "id": "new-20261207-1",
 "name": "나비잠 울트라씬듀얼핏 팬티 기저귀 중형~주니어형 1박스(6팩)",
 "brand": "나비잠",
 "price": 53900,
 "was": 69000,
 "disc": 21,
 "unitLabel": "1팩당",
 "unitValue": 8983,
 "unitBase": 6,
 "unitWord": "팩",
 "badges": ["무료배송"],
 "condition": "무료배송 · 6팩(사이즈 선택) · 12/9(수) 이내 도착",
 "source": "오늘의집",
 "sourceNote": "21% 할인(정가 69,000원 → 53,900원) · 6팩 1박스 사이즈 선택(중형~주니어형) · 1팩당 8,983원 · 리뷰 926(4.9) · 일회용·수영장기저귀 9위 · 무료배송(제주/도서산간 3,000원) · 12/9(수) 이내 도착 94% · " + NOW + " 확인",
 "checked": NOW,
 "url": "https://store.ohou.se/goods/4226936",
 "refUrl": "",
 "note": "보솜이 5단계 104매 옵션 미노출로 교체 편성",
 "ages": ["infant", "toddler"],
 "cat": "기저귀·물티슈",
 "emoji": "🧷",
 "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-549802770714688.jpg?w=1200",
 "addedAt": NOWISO,
}
d["deals"][idx] = new

# 라이브 추가 (12/12 카카오 2건, 12/13 네이버 1건)
d["lives"].extend([
 {
  "id": "lv-20261212-2",
  "date": "2026-12-12",
  "time": "11:30",
  "platform": "카카오 쇼핑라이브",
  "title": "겨울필수템 삼립호빵 굿즈에디션 라이브특가",
  "tag": "구매인증 시 호찜이·단팥호빵 증정 · 톡딜위크 7% 할인",
  "note": "삼립호빵 굿즈에디션/단팥/야채/피자 2박스 32,900원 → 24,900원(24%) · 무료배송",
  "url": "https://shoppinglive.kakao.com/live/62372",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261206212948_d14f44f617e7428e84f481c6bf20899c.png?type=thumb&opt=R1080x1080",
 },
 {
  "id": "lv-20261212-3",
  "date": "2026-12-12",
  "time": "17:00",
  "platform": "카카오 쇼핑라이브",
  "title": "호풍미 호박고구마 특상 5kg 해남직송! 담백달콤한 고구마",
  "tag": "쫀드기 10개입 5명 증정 · 3만원 이상 1,000원 쿠폰",
  "note": "제철특가 호박고구마(특상) 3kg부터 31,800원~ · 해남직송",
  "url": "https://shoppinglive.kakao.com/live/62654",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261202171924_2a6be024207e4801b97e31a35696ea7c.jpg?type=thumb&opt=R1080x1080",
 },
 {
  "id": "lv-20261213-1",
  "date": "2026-12-13",
  "time": "11:00",
  "platform": "네이버 쇼핑라이브",
  "title": "🎄크리스마스 선물은 널담! 달달한 마음 전하기🎅❣️",
  "tag": "방송알림 쿠폰 · 최대 52% 할인 · 전 상품 무료배송",
  "note": "뚱카롱 16구 38,900원 → 23,900원(38%) · 슈톨렌 450g 32,000원 → 16,900원(47%)",
  "url": "https://shoppinglive.naver.com/livebridge/2112894",
  "image": "https://g-selected.pstatic.net/MjAyNjExMzBfMjY1/MDAxNzk2MDI3OTQ5OTM0.Fos41L1qcCZkE6fuolk98B2QUU7sfwQ2udNOF6lCgcIg.IgkE3DxKFVU7Wn9HYVAqxXtfkO5-c04plOMDfCMtP0gg.PNG/image.png?type=w600_q90",
 },
])

d["lives"].sort(key=lambda l: (l["date"], l["time"]))

d["updatedAt"] = NOWISO

# 검증
ids = [x["id"] for x in d["deals"]]
assert len(ids) == len(set(ids)), "duplicate id"
assert len(d["deals"]) >= 100, len(d["deals"])
for x in d["deals"]:
    if x["was"] and x["price"]:
        calc = int((x["was"] - x["price"]) * 100 // x["was"])
        if x["disc"] is not None and abs(calc - x["disc"]) > 1:
            print("disc mismatch", x["id"], x["disc"], calc)
    assert "2026-12-08" not in x["checked"] and x["checked"] <= NOW, x["id"]

json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("deals", len(d["deals"]), "lives", len(d["lives"]), "updatedAt", d["updatedAt"])
