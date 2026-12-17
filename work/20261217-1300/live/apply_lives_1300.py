#!/usr/bin/env python3
"""2026-12-17 13시 회차: 라이브 편성표 갱신 — 시작 지난 항목 제거 + 네이버 신규 3건 보충."""
import json, re, urllib.request, datetime, time, copy

NOW = datetime.datetime(2026, 12, 17, 13, 10)
ADD_BIDS = ["2094376", "2107226", "2132424"]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

D = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(D, encoding="utf-8"))
backup = copy.deepcopy(d)
nv = json.load(open("/workspace/subak-hotdeal/work/20261217-1300/live/nv_timeline_full.json", encoding="utf-8"))

idx = {}
for k, items in nv.items():
    for it in items:
        b = it.get("broadcast") or {}
        idx[str(b.get("id"))] = it

# 1) 시작 지난 항목 제거
removed = []
keep = []
for x in d["lives"]:
    dt = datetime.datetime.strptime(x["date"] + " " + x["time"], "%Y-%m-%d %H:%M")
    if dt <= NOW:
        removed.append(x)
    else:
        keep.append(x)
d["lives"] = keep

# 2) 네이버 신규 보충
added = []
for bid in ADD_BIDS:
    it = idx.get(bid)
    if not it:
        print("MISSING", bid); continue
    b = it["broadcast"]
    start = b["expectedStartDate"]
    date = start[:10]; hm = start[11:16]
    owner = (it.get("owner") or {}).get("name") or ""
    bridge = it.get("bridge") or {}
    prods = it.get("shoppingProducts") or []
    p = next((q for q in prods if q.get("represent")), prods[0] if prods else {})
    price = p.get("price"); disc = p.get("discountRate")
    mall = p.get("mallName") or ""
    pname = p.get("name") or ""
    note_bits = [owner]
    if pname:
        s = pname
        if price:
            s += " %s원" % format(int(price), ",")
        if disc:
            s += "(%s%% 할인)" % disc
        note_bits.append(s)
    if mall:
        note_bits.append(mall)
    tag = (bridge.get("title") or "").strip() or owner
    img = b.get("standByImage") or ""
    if img and "?" not in img:
        img += "?type=w600_q90"
    card = {
        "id": "lv-%s-%s" % (date.replace("-", ""), bid),
        "date": date, "time": hm,
        "platform": "네이버 쇼핑라이브",
        "title": b["title"],
        "tag": tag,
        "note": " · ".join([x for x in note_bits if x]),
        "url": "https://shoppinglive.naver.com/livebridge/%s" % bid,
        "image": img,
    }
    try:
        r = urllib.request.Request(card["url"], headers={"User-Agent": UA})
        with urllib.request.urlopen(r, timeout=30) as f:
            html = f.read().decode("utf-8", "ignore")
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        card["_page"] = f.status
        card["_pagetitle"] = (m.group(1).strip()[:60] if m else "")
    except Exception as e:
        card["_page"] = "ERR %s" % e
    try:
        r = urllib.request.Request(card["image"], headers={"User-Agent": UA})
        with urllib.request.urlopen(r, timeout=30) as f:
            card["_img"] = f.status
            card["_imglen"] = len(f.read())
    except Exception as e:
        card["_img"] = "ERR %s" % e
    added.append(card)
    time.sleep(0.4)

d["lives"].extend(added)
d["lives"].sort(key=lambda x: (x["date"], x["time"], 0 if x["platform"].startswith("카카오") else 1))
d["updatedAt"] = "2026-12-17T13:14:00+09:00"

json.dump(d, open(D, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(backup, open("/workspace/subak-hotdeal/work/20261217-1300/live/deals.backup.lives_1300.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("### 제거 %d건" % len(removed))
for x in removed:
    print(" -", x["date"], x["time"], x["platform"], x["title"][:40], x["id"])
print("### 추가 %d건" % len(added))
for c in added:
    print(" +", c["date"], c["time"], c["id"], c["_page"], c["_img"], c["_imglen"], "|", c["title"][:45])
    print("     page title:", c["_pagetitle"][:60])
    print("     note:", c["note"][:110])
    print("     tag:", c["tag"][:60])
print("lives:", len(backup["lives"]), "->", len(d["lives"]))
