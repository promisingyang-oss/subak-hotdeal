#!/usr/bin/env python3
"""2026-12-17 12시 회차: deals 25건 확인 반영 + 6건 교체(3일 경과 3 · 가격 인상 2 · 일시품절 1)."""
import json, datetime

D = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(D, encoding="utf-8"))
CHK = "2026-12-17 12:12"
NOWISO = "2026-12-17T12:12:00+09:00"

CHECKED_IDS = [  # 실제 페이지 확인 25건 중 유지 22건
    "new-20261216-3", "new-20261216-4", "new-20261215-2", "new-20261217-2",
    "new-20261216-1", "new-20261216-2",
    "new-20261217-a1", "new-20261217-a2", "new-20261217-a3", "new-20261217-a4",
    "new-20261217-a5", "new-20261217-a6", "new-20261217-a7", "new-20261217-a8",
    "new-20261217-a9", "new-20261217-a10", "new-20261217-a11",
    "new-20261217-b2", "new-20261217-b3", "new-20261217-b4", "new-20261217-b5",
    "new-20261217-b6",
]
DROP = {
    "new-20261217-1": "G마켓 쿠폰가 6,210→6,350원 인상",
    "new-20261215-1": "무신사 19,470→20,610원 인상(81→79%)",
    "new-20261217-b1": "오늘의집 일시품절(OutOfStock)",
    "new-20261214-3": "addedAt 12-14 3일 경과",
    "new-20261214-4": "addedAt 12-14 3일 경과",
    "new-20261214-5": "addedAt 12-14 3일 경과",
}


def card(**kw):
    base = dict(unitLabel="", unitValue=None, unitBase=None, unitWord="", refUrl="",
                addedAt=NOWISO)
    base.update(kw)
    return base


NEW = [
    card(id="new-20261217-c1", name="한파 아동 부츠 패딩 털 겨울 신발 방한화",
         brand="페이퍼플레인키즈", price=9300, was=41300, disc=77,
         badges=["무료배송"],
         condition="41,300 → 9,300원(77%) · 무료배송 · 오늘출발(오후 4시 전) · 내일(12/18) 도착 확률 94%",
         source="G마켓", sourceNote="2026-12-17 12:20 G마켓 상품 페이지(399093558) 확인 · 기존가 41,300원 · 할인률 77% · 쿠폰가 9,300원 · 무료배송(한진택배) · 제주/도서 3,000원 추가",
         checked="2026-12-17 12:20", url="https://item.gmarket.co.kr/Item?goodscode=399093558",
         note="한파용 아동 패딩 털부츠. 77% 할인 9,300원, 오늘 출발.",
         ages=["kids", "family"], cat="키즈", emoji="🥾",
         image="https://gdimg.gmarket.co.kr/399093558/still/1000"),

    card(id="new-20261217-c2", name="[키즈] 웬딘 뽀글이 클리어 방한 부츠 WTSDR4h3099",
         brand="착한구두", price=30900, was=49900, disc=38,
         badges=["조건부 무료배송"],
         condition="49,900 → 30,900원(38%) · 배송비 3,000원(5만원 이상 무료) · 제주/도서 3,000원 추가 · 재고 있음",
         source="29CM", sourceNote="2026-12-17 12:18 29CM 상품 페이지 확인 · 49,900원 → 30,900원(38%) · 재고 있음(InStock) · 배송비 3,000원(5만원 이상 무료)",
         checked="2026-12-17 12:18", url="https://www.29cm.co.kr/products/3677388",
         note="뽀글이 클리어 방한 부츠(150~210mm). 클리어런스 38% 할인.",
         ages=["kids"], cat="키즈", emoji="🥾",
         image="https://img.29cm.co.kr/item/202608/11f19ad1b1228d9085e16fb9af639603.jpg"),

    card(id="new-20261217-c3", name="버밍엄 타탄체크 피치기모 키즈 잠옷 상하세트 (90~150)",
         brand="오셀픽", price=18130, was=38900, disc=53,
         badges=["조건부 무료배송"],
         condition="38,900 → 18,130원(53%) · 배송비 3,000원(7만원 이상 무료) · 제주/도서 3,000원 추가 · 재고 있음",
         source="29CM", sourceNote="2026-12-17 12:17 29CM 상품 페이지 확인 · 38,900원 → 18,130원(53%) · 재고 있음(InStock) · 배송비 3,000원(7만원 이상 무료) · 리뷰 6",
         checked="2026-12-17 12:17", url="https://www.29cm.co.kr/products/4308667",
         note="타탄체크 패턴 피치기모 키즈 잠옷. 형제 커플 파자마로 인기, 53% 할인.",
         ages=["kids"], cat="키즈", emoji="🌙",
         image="https://img.29cm.co.kr/item/202610/11f1c86a65486d9f99ae63b5641eb180.jpg"),

    card(id="new-20261217-c4", name="고불소 아기 유아 어린이 치약 2개 + 1단계 칫솔 4개 세트",
         brand="블랑키즐", price=22500, was=44000, disc=48,
         badges=["무료배송"],
         condition="44,000 → 22,500원(48%) · 무료배송 · 제주/도서 3,000원 추가 · 리뷰 44 · 구매 TOP 50 구강용품",
         source="오늘의집", sourceNote="2026-12-17 12:16 오늘의집 상품 페이지 확인 · 44,000원 → 22,500원(48%) · 무료배송 · 재고 있음(isSoldOut false) · 평점 4.9 리뷰 44",
         checked="2026-12-17 12:16", url="https://store.ohou.se/goods/2774520",
         note="애플망고향 고불소 치약 2개 + 1단계 칫솔 4개. 6개월~36개월용 세트 48% 할인.",
         ages=["infant", "toddler"], cat="유아용품", emoji="🪥",
         image="https://prs.ohou.se/apne2/any/uploads/productions/v1-338477946355776.jpg"),

    card(id="new-20261217-c5", name="[산지직송] 탱글탱글 대추방울토마토 2kg 로얄과",
         brand="이프레시", price=9900, was=27900, disc=64,
         badges=["무료배송"],
         condition="27,900 → 9,900원(64%) · 무료배송 · 제주/도서 배송 불가 · 리뷰 5,786 · 12/23 이내 도착",
         source="오늘의집", sourceNote="2026-12-17 12:15 오늘의집 상품 페이지 확인 · 27,900원 → 9,900원(64%) · 무료배송 · 재고 있음(isSoldOut false) · 구매 4위 · 리뷰 5,786",
         checked="2026-12-17 12:15", url="https://store.ohou.se/goods/3963923",
         note="산지직송 대추방울토마토 2kg. 과일 구매 4위, 64% 할인 9,900원.",
         ages=["family", "kids"], cat="과일·채소", emoji="🍅",
         image="https://prs.ohouse.com/apne2/any/uploads/productions/images/v1-470824801046656.jpg"),

    card(id="new-20261217-c6", name="쁘띠첼 복숭아 푸딩 과일젤리 90g 3개×2개 (총 6개)",
         brand="CJ", price=9900, was=15900, disc=37,
         badges=["무료배송"],
         condition="15,900 → 9,900원(37%) · 무료배송 · 재고 있음",
         source="오늘의집", sourceNote="2026-12-17 12:15 오늘의집 상품 페이지 확인 · 15,900원 → 9,900원(37%) · 무료배송 · 재고 있음(isSoldOut false)",
         checked="2026-12-17 12:15", url="https://store.ohou.se/goods/2157677",
         note="아이 간식용 복숭아 푸딩 6개입. 37% 할인 9,900원.",
         ages=["toddler", "kids"], cat="간식", emoji="🍮",
         image="https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/1635921/1687769356420.jpg"),
]

deals = d["deals"]
before = len(deals)
removed = [x for x in deals if x["id"] in DROP]
assert len(removed) == 6, [x["id"] for x in removed]
deals = [x for x in deals if x["id"] not in DROP]

for x in deals:
    if x["id"] in CHECKED_IDS:
        x["checked"] = CHK
deals = NEW + deals  # 새 특가를 목록 앞에 넣고 기존 순서 유지
d["deals"] = deals
d["updatedAt"] = NOWISO

json.dump(d, open(D, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("deals", before, "->", len(d["deals"]))
print("checked 갱신:", sum(1 for x in d["deals"] if x["checked"] == CHK))
for x in d["deals"]:
    if x["id"].startswith("new-20261217-c"):
        print(" +", x["id"], x["cat"], x["name"][:40], x["price"], x["was"], x["disc"])
for x in removed:
    print(" -", x["id"], x["cat"], x["name"][:40], x["price"], "|", DROP[x["id"]])
