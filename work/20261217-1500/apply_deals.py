#!/usr/bin/env python3
"""2026-12-17 15시 회차: deals checked/sourceNote 갱신 + updatedAt."""
import json, datetime

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
STAMP = NOW.strftime("%Y-%m-%d %H:%M")
SHORT = NOW.strftime("%m/%d %H:%M")

base = "/workspace/subak-hotdeal/work/20261217-1500/"
d = json.load(open(base + "deals.lives.json", encoding="utf-8"))
by = {x["id"]: x for x in d["deals"]}
ver = {v["id"]: v for v in json.load(open(base + "verify25.json", encoding="utf-8"))}

OU = ["new-20261217-a29", "new-20261217-a30", "new-20261217-a31", "new-20261217-a32", "new-20261217-a33",
      "new-20261217-a34", "new-20261217-a36", "new-20261217-a37", "new-20261217-a38", "new-20261217-a39",
      "new-20261217-a40", "new-20261217-a41", "new-20261217-a42", "new-20261217-a43",
      "new-20261215-2", "new-20261216-1", "new-20261216-2"]
GM = {"new-20261217-a19": (6720, 25700, 73), "new-20261217-a20": (9520, 11900, 20),
      "new-20261217-a21": (9900, 13000, 23), "new-20261217-a22": (19410, 29850, 34),
      "new-20261217-a23": (40500, 56900, 28), "new-20261217-a35": (38900, 50470, 22),
      "new-20261217-a44": (34850, 41000, 15), "new-20261217-a45": (10630, 15900, 33)}

changed = []
for i in OU:
    x = by[i]
    v = ver[i]
    assert int(v["sellingPrice"]) == x["price"], (i, v["sellingPrice"], x["price"])
    assert int(v["regularPrice"]) == x["was"], (i, v["regularPrice"], x["was"])
    assert v["isSoldOut"] == "false"
    line = "%s 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음) → 유지" % (
        SHORT, format(x["price"], ","), format(x["was"], ","), x["disc"])
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP
    changed.append(i)

for i, (p, w, pct) in GM.items():
    x = by[i]
    assert x["price"] == p and x["was"] == w and x["disc"] == pct, i
    line = "%s 재확인(G마켓 기존가 %s원·할인률 %d%%·판매가 %s원 유지) → 유지" % (
        SHORT, format(w, ","), pct, format(p, ","))
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP
    changed.append(i)

# 3일(72시간) 기준 확인
oldest = min(d["deals"], key=lambda x: x["addedAt"])
age_h = (NOW - datetime.datetime.fromisoformat(oldest["addedAt"])).total_seconds() / 3600
print("oldest addedAt", oldest["addedAt"], oldest["id"], "age %.1fh" % age_h)

d["updatedAt"] = NOW.strftime("%Y-%m-%dT%H:%M:00+09:00")
json.dump(d, open(base + "deals.new.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("changed", len(changed), "deals", len(d["deals"]), "lives", len(d["lives"]), "updatedAt", d["updatedAt"])
