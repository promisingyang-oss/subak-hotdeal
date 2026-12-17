#!/usr/bin/env python3
"""c6 교체(간식 중복 회피: 쁘띠첼 푸딩 → 요미요미 쌀떡뻥) + 확인 시각 정규화."""
import json, datetime

D = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(D, encoding="utf-8"))
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
today = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:00+09:00")

for x in d["deals"]:
    if x["id"] == "new-20261217-c6":
        x.update(dict(
            name="요미요미 유기농 쌀떡뻥 사과와당근 30g×6봉",
            brand="매일유업",
            price=17900, was=25700, disc=30,
            badges=["무료배송"],
            condition="25,700 → 17,900원(30%) · 무료배송 · 제주/도서 5,000원 추가 · 내일(12/18) 이내 도착",
            source="오늘의집",
            sourceNote="2026-12-17 12:16 오늘의집 상품 페이지 확인 · 25,700원 → 17,900원(30%) · 무료배송 · 재고 있음(isSoldOut false)",
            checked="2026-12-17 12:16",
            url="https://store.ohou.se/goods/3808163",
            note="매일유업 요미요미 유기농 쌀떡뻥 6봉. 30% 할인 17,900원, 내일 도착.",
            ages=["infant", "toddler"], cat="간식", emoji="🍪",
            image="https://prs.ohouse.com/apne2/any/uploads/productions/v1-433054758408256.jpg",
        ))
    if x["id"] in ("new-20261217-c1", "new-20261217-c2", "new-20261217-c3",
                   "new-20261217-c4", "new-20261217-c5"):
        x["checked"] = "2026-12-17 12:16"

d["updatedAt"] = today
json.dump(d, open(D, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("updatedAt", today, "| now", now)
print([ (x["id"], x["checked"], x["cat"], x["name"][:30]) for x in d["deals"] if x["id"].startswith("new-20261217-c") ])
