import json, re
W = "/workspace/subak-hotdeal/work/20261217-1600/live"
d = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
lives = d["lives"]
nv_have = set()
kk_have = set()
for l in lives:
    u = l["url"]
    m = re.search(r"livebridge/(\d+)", u)
    if m: nv_have.add(m.group(1))
    m = re.search(r"shoppinglive\.kakao\.com/live/(\d+)", u)
    if m: kk_have.add(m.group(1))

# Naver
nv = json.load(open(W + "/nv_timeline_1600.json", encoding="utf-8"))
seen = {}
for key, items in nv.items():
    for it in items:
        b = it.get("broadcast") or {}
        bid = str(b.get("id"))
        if bid in seen or bid in nv_have: continue
        st = b.get("broadcastStatus") or b.get("status") or ""
        seen[bid] = {
            "id": bid,
            "date": (b.get("expectedStartDate") or "")[:10],
            "time": (b.get("expectedStartDate") or "")[11:16],
            "title": b.get("title"),
            "status": st,
            "categoryId": b.get("categoryId"),
            "channel": ((b.get("channel") or {}).get("name")),
            "thumb": (b.get("imageUrl") or b.get("thumbnailImageUrl") or b.get("image")),
            "uri": b.get("uri") or b.get("linkUrl"),
        }
print("NAVER new (not in lives):", len(seen))
for k, v in sorted(seen.items(), key=lambda x: (x[1]["date"], x[1]["time"])):
    print(v["date"], v["time"], v["status"], v["categoryId"], v["channel"], "|", (v["title"] or "")[:70])
json.dump(seen, open(W + "/nv_new.json", "w"), ensure_ascii=False, indent=1)

# Kakao
kk = json.load(open(W + "/kk_cal_1600.json", encoding="utf-8"))
knew = {}
for key, data in kk.items():
    for c in (data.get("contents") or []):
        cid = str(c.get("liveId") or c.get("id") or "")
        if not cid or cid in knew or cid in kk_have: continue
        knew[cid] = {
            "id": cid,
            "date": str(c.get("startDateYmd") or c.get("displayStartDate") or "")[:8],
            "time": c.get("startTime") or c.get("startTimeHms") or "",
            "title": c.get("title"),
            "tab": key,
            "channel": ((c.get("seller") or {}).get("name") or c.get("sellerName")),
            "thumb": (c.get("imageUrl") or c.get("thumbnailUrl")),
        }
print("\nKAKAO new (not in lives):", len(knew))
for k, v in sorted(knew.items(), key=lambda x: (x[1]["date"], x[1]["time"])):
    print(v["date"], v["time"], v["tab"], v["channel"], "|", (v["title"] or "")[:70])
json.dump(knew, open(W + "/kk_new.json", "w"), ensure_ascii=False, indent=1)
