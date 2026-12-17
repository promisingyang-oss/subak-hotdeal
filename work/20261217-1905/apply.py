#!/usr/bin/env python3
"""2026-12-17 19시 회차: deals 25건 checked/sourceNote 갱신 · 라이브 시작 지난 4건 제거(신규 0)."""
import json, datetime, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
STAMP = NOW.strftime("%Y-%m-%d %H:%M")
SHORT = NOW.strftime("%m/%d %H:%M")
print("now", STAMP)

P = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(P, encoding="utf-8"))
by = {x["id"]: x for x in d["deals"]}
ver = {v["id"]: v for v in json.load(open("verify25.json", encoding="utf-8")) if v.get("status") == 200}
gm = json.load(open("gm.json", encoding="utf-8"))

targets = open("targets.txt").read().split()
assert len(targets) == 25
updated, fixes = [], []

# ── 오늘의집 17건: curl_cffi 값 대조 ──────────────────────────────
for i, v in ver.items():
    if v["source"] != "오늘의집":
        continue
    x = by[i]
    assert v["status"] == 200 and int(v["sellingPrice"]) == x["price"], (i, v.get("sellingPrice"), x["price"])
    if x["was"]:
        assert int(v["regularPrice"]) == x["was"], (i, v.get("regularPrice"), x["was"])
        line = "%s 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음) → 유지" % (
            SHORT, format(x["price"], ","), format(x["was"], ","), x["disc"])
    else:
        line = "%s 재확인(오늘의집 %s원 단일가·재고 있음) → 유지" % (SHORT, format(x["price"], ","))
    assert v["isSoldOut"] == "false" and v["isBuyable"] == "true", i
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP
    updated.append(i)

# ── G마켓 8건: 브라우저 화면 값 대조 ─────────────────────────────
for i, g in gm.items():
    x = by[i]
    assert g["status"] == 200 and g["price"] == x["price"] and g["was"] == x["was"] and g["disc"] == x["disc"], i
    assert g["buy"] is True, i
    line = "%s 재확인(브라우저 화면: 기존가 %s원·할인률 %d%%·%s원·구매하기 노출) → 유지" % (
        SHORT, format(g["was"], ","), g["disc"], format(g["price"], ","))
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    if g.get("cond_fix"):
        x["condition"] = g["cond_fix"]
        fixes.append((i, g["cond_fix"]))
    x["checked"] = STAMP
    updated.append(i)

assert len(updated) == 25, len(updated)

# ── 라이브: 시작 지난 4건 제거 ───────────────────────────────────
past_ids = ["lv-20261217-2107839", "lv-20261217-2108846", "lv-20261217-2124867", "lv-20261217-229"]
before = len(d["lives"])
have = {l["id"] for l in d["lives"]}
assert all(p in have for p in past_ids), [p for p in past_ids if p not in have]
d["lives"] = [l for l in d["lives"] if l["id"] not in past_ids]
print("lives", before, "->", len(d["lives"]))

d["updatedAt"] = NOW.isoformat(timespec="seconds")
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ── 검증 ────────────────────────────────────────────────────────
d2 = json.load(open(P, encoding="utf-8"))
print("deals", len(d2["deals"]), "lives", len(d2["lives"]))
print(collections.Counter(x["checked"] for x in d2["deals"]))
print(collections.Counter(x["source"] for x in d2["deals"]))
print(collections.Counter(x["cat"] for x in d2["deals"]))
past = [l for l in d2["lives"] if datetime.datetime.strptime(l["date"] + " " + l["time"], "%Y-%m-%d %H:%M").replace(tzinfo=KST) <= NOW]
print("past lives:", past)
print("no image:", [l["id"] for l in d2["lives"] if not l.get("image")])
print("dup id:", [k for k, c in collections.Counter(l["id"] for l in d2["lives"]).items() if c > 1])
print("dup url:", [u for u, c in collections.Counter(l["url"] for l in d2["lives"]).items() if c > 1])
print("dup deal id:", [k for k, c in collections.Counter(x["id"] for x in d2["deals"]).items() if c > 1])
print("dup deal url:", [u for u, c in collections.Counter(x["url"] for x in d2["deals"]).items() if c > 1])
print("weekend", len(d2["weekend"]), "gonggu", len(d2["gonggu"]), d2["weekendUpdatedAt"], d2["gongguUpdatedAt"])
print("updatedAt", d2["updatedAt"])
print("cond fixes:", fixes)
print("oldest addedAt:", min((x["addedAt"], x["id"]) for x in d2["deals"]))
