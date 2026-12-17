#!/usr/bin/env python3
"""2026-12-17 16시 회차: deals checked/sourceNote 갱신 + updatedAt."""
import json, datetime

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
STAMP = NOW.strftime("%Y-%m-%d %H:%M")
SHORT = NOW.strftime("%m/%d %H:%M")

base = "/workspace/subak-hotdeal/work/20261217-1600/"
d = json.load(open(base + "deals.lives.json", encoding="utf-8"))
by = {x["id"]: x for x in d["deals"]}
ver = {v["id"]: v for v in json.load(open(base + "verify25.json", encoding="utf-8"))}
v29 = {v["id"]: v for v in json.load(open(base + "verify29.json", encoding="utf-8"))}

OU = ["new-20261217-c4", "new-20261217-c5", "new-20261217-c6",
      "new-20261217-b2", "new-20261217-b3", "new-20261217-b4", "new-20261217-b5", "new-20261217-b6",
      "new-20261217-2", "new-20261216-3", "new-20261216-4"]
CM = ["new-20261217-c2", "new-20261217-c3", "new-20261217-a1", "new-20261217-a2", "new-20261217-a3",
      "new-20261217-a4", "new-20261217-a5", "new-20261217-a6", "new-20261217-a7", "new-20261217-a8",
      "new-20261217-a9", "new-20261217-a10", "new-20261217-a11"]
GM = {"new-20261217-c1": (9300, 41300, 77)}

changed = []
for i in OU:
    x = by[i]
    v = ver[i]
    assert int(v["sellingPrice"]) == x["price"], (i, v["sellingPrice"], x["price"])
    assert int(v["regularPrice"]) == x["was"], (i, v["regularPrice"], x["was"])
    assert v["isSoldOut"] == "false" and v["isBuyable"] == "true", i
    line = "%s 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음) → 유지" % (
        SHORT, format(x["price"], ","), format(x["was"], ","), x["disc"])
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP
    changed.append(i)

for i in CM:
    x = by[i]
    v = v29[i]
    assert v["price"] == x["price"], (i, v["price"], x["price"])
    assert v["was"] == x["was"], (i, v["was"], x["was"])
    extra = "·일부 사이즈(140·150) 일시품절, 상품 판매중" if i == "new-20261217-a5" else "·품절 표기 없음"
    line = "%s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지%s) → 유지" % (
        SHORT, format(x["price"], ","), format(x["was"], ","), x["disc"], extra)
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP
    changed.append(i)

for i, (p, w, pct) in GM.items():
    x = by[i]
    assert x["price"] == p and x["was"] == w and x["disc"] == pct, i
    line = "%s 재확인(브라우저 화면: 기존가 %s원·할인률 %d%%·판매가 %s원·구매하기 노출) → 유지" % (
        SHORT, format(w, ","), pct, format(p, ","))
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP
    changed.append(i)

# 표기 문구(가격과 무관) — 16시 기준 페이지 표시와 어긋난 배송 문구 정정
cond_fix = {
    "new-20261217-c1": "41,300 → 9,300원(77%) · 무료배송 · 오늘출발 마감(내일 출발) · 12/19(토) 도착 확률 94%",
    "new-20261217-b2": "무료배송 · 오늘출발 마감(내일 출발) · 4가지 맛 8봉 세트",
    "new-20261217-b4": "무료배송 · 오늘출발 마감(내일 출발) · 치즈·버터 순위 5위 · 후기 41",
    "new-20261217-b5": "무료배송 · 오늘출발 마감(내일 출발) · 개별포장 6개입 ×3박스 구성",
    "new-20261217-b6": "3,000원 배송비(1만원 이상 무료) · 오늘출발 마감(내일 출발) · 단호박 6개입",
}
for i, c in cond_fix.items():
    by[i]["condition"] = c
x = by["new-20261216-3"]
x["condition"] = x["condition"].replace("13:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)")

oldest = min(d["deals"], key=lambda x: x["addedAt"])
age_h = (NOW - datetime.datetime.fromisoformat(oldest["addedAt"])).total_seconds() / 3600
print("oldest addedAt", oldest["addedAt"], oldest["id"], "age %.1fh" % age_h)
print("checked set:", len(changed), "unique", len(set(changed)))

d["updatedAt"] = NOW.strftime("%Y-%m-%dT%H:%M:00+09:00")
json.dump(d, open(base + "deals.new.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("deals", len(d["deals"]), "lives", len(d["lives"]), "updatedAt", d["updatedAt"])
