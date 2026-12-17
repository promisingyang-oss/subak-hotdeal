#!/usr/bin/env python3
"""2026-12-17 20시 회차 반영: checked/sourceNote 갱신, a5 옵션 상태 정정, 시작한 라이브 제거."""
import json, re, shutil

P = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(P, encoding="utf-8"))
by_id = {x["id"]: x for x in d["deals"]}

TARGETS = """new-20261217-c1 new-20261217-c2 new-20261217-c3 new-20261217-c4 new-20261217-c5 new-20261217-c6
new-20261217-a1 new-20261217-a2 new-20261217-a3 new-20261217-a4 new-20261217-a5 new-20261217-a6 new-20261217-a7
new-20261217-a8 new-20261217-a9 new-20261217-a10 new-20261217-a11 new-20261217-b2 new-20261217-b3 new-20261217-b4
new-20261217-b5 new-20261217-b6 new-20261217-2 new-20261216-3 new-20261216-4""".split()
TS = "2026-12-17 20:12"

changed = []
for i in TARGETS:
    x = by_id[i]
    p, w, dc = x["price"], x.get("was"), x.get("disc")
    wfmt = "{:,}".format(w) if w else "-"
    if x["source"] == "오늘의집":
        add = "%s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음) → 유지" % (TS[5:], "{:,}".format(p), wfmt, dc)
    elif x["source"] == "29CM":
        if i == "new-20261217-a5":
            add = "%s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·일부 사이즈(90·150) 일시품절, 100~140 판매중·상품 판매중) → 유지" % (TS[5:], "{:,}".format(p), wfmt, dc)
        else:
            add = "%s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·품절 표기 없음, 전 사이즈 판매중) → 유지" % (TS[5:], "{:,}".format(p), wfmt, dc)
    else:  # G마켓
        add = "%s 재확인(브라우저 화면: 기존가 41,300원·할인률 77%%·판매가 9,300원·구매하기 노출·무료배송·12/19(토) 도착 확률 94%%) → 유지" % TS[5:]
    x["checked"] = TS
    x["sourceNote"] = (x.get("sourceNote") or "").rstrip() + " · " + add
    changed.append(i)

# 라이브: 이미 시작한 방송 제거
before = len(d["lives"])
d["lives"] = [l for l in d["lives"] if l["id"] != "lv-20261217-63102"]
removed = before - len(d["lives"])

d["updatedAt"] = "2026-12-17T20:20:00+09:00"
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("updated deals:", len(changed), "lives removed:", removed, "lives now:", len(d["lives"]))
