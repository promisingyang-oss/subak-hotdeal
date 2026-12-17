#!/usr/bin/env python3
"""2026-12-17 13시 회차: deals 25건 확인 반영 + 1건 교체(b27 일시품절 -> 맛꾼 한라봉 2kg)."""
import json

D = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(D, encoding="utf-8"))
CHK = "2026-12-17 13:10"
NOWISO = "2026-12-17T13:10:00+09:00"

# 실제 페이지 확인 25건 중 유지 24건 (b7~b31, b27 제외)
CHECKED_IDS = [
    "new-20261217-b7", "new-20261217-b8", "new-20261217-b9", "new-20261217-b10",
    "new-20261217-b11", "new-20261217-b12", "new-20261217-b13", "new-20261217-b14",
    "new-20261217-b15", "new-20261217-b16", "new-20261217-b17", "new-20261217-b18",
    "new-20261217-b19", "new-20261217-b20", "new-20261217-b21", "new-20261217-b22",
    "new-20261217-b23", "new-20261217-b24", "new-20261217-b25", "new-20261217-b26",
    "new-20261217-b28", "new-20261217-b29", "new-20261217-b30", "new-20261217-b31",
]
DROP = {
    "new-20261217-b27": "오늘의집 일시품절(isSoldOut true·본문 '일시품절')",
}

NEW = [{
    "unitLabel": "100g당", "unitValue": 745, "unitBase": 2000, "unitWord": "g",
    "refUrl": "", "addedAt": NOWISO,
    "id": "new-20261217-c7",
    "name": "맛꾼 제주 고당도 한라봉 2kg 외 천혜향/레드향",
    "brand": "맛꾼",
    "price": 14900, "was": 30900, "disc": 51,
    "badges": ["무료배송"],
    "condition": "30,900 → 14,900원(51%) · 무료배송 · 제주 고당도 한라봉 2kg · 제주도/도서산간 배송 불가 · 평점 4.6 · 리뷰 205",
    "source": "오늘의집",
    "sourceNote": "2026-12-17 13:08 오늘의집 상품 페이지 확인 · 30,900원 → 14,900원(51%) · 무료배송 · 재고 있음(isSoldOut false) · 평점 4.6 · 리뷰 205 · 제주도/도서산간 배송 불가",
    "checked": CHK,
    "url": "https://store.ohou.se/goods/1725553",
    "note": "제주 고당도 한라봉 2kg. 겨울 제철 만감류, 51% 할인 14,900원.",
    "ages": ["family", "kids"],
    "cat": "과일·채소",
    "emoji": "🍊",
    "image": "https://prs.ohou.se/apne2/any/uploads/productions/images/v1-330769670049920.jpg",
}]

deals = d["deals"]
before = len(deals)
removed = [x for x in deals if x["id"] in DROP]
assert len(removed) == 1, [x["id"] for x in removed]
assert len(CHECKED_IDS) == 24
assert all(any(x["id"] == i for x in deals) for i in CHECKED_IDS)
assert not any(x["id"] == "new-20261217-c7" for x in deals)

deals = [x for x in deals if x["id"] not in DROP]
for x in deals:
    if x["id"] in CHECKED_IDS:
        x["checked"] = CHK
deals = NEW + deals
d["deals"] = deals
d["updatedAt"] = NOWISO

json.dump(d, open(D, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("deals", before, "->", len(d["deals"]))
print("checked 갱신:", sum(1 for x in d["deals"] if x["checked"] == CHK))
for x in removed:
    print(" -", x["id"], x["cat"], x["name"][:40], x["price"], "|", DROP[x["id"]])
print(" +", NEW[0]["id"], NEW[0]["cat"], NEW[0]["name"], NEW[0]["price"], NEW[0]["was"], NEW[0]["disc"])
