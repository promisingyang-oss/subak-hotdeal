import json, re, datetime
W = "/workspace/subak-hotdeal/work/20261226-0800/live"
KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
d = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
lives = d["lives"]
nv_have, kk_have = set(), set()
for l in lives:
    m = re.search(r"livebridge/(\d+)", l["url"])
    if m: nv_have.add(m.group(1))
    m = re.search(r"shoppinglive\.kakao\.com/live/(\d+)", l["url"])
    if m: kk_have.add(m.group(1))
print("have naver", len(nv_have), "have kakao", len(kk_have), "total lives", len(lives))
past=[l for l in lives if datetime.datetime.strptime(l['date']+' '+l['time'],'%Y-%m-%d %H:%M').replace(tzinfo=KST) <= NOW]
print('past', len(past), [ (l['id'],l['date'],l['time']) for l in past])

nv = json.load(open(W + "/nv_timeline_1226_08.json", encoding="utf-8"))
seen = {}
allids=set()
for key, items in nv.items():
    for it in items:
        b = it.get("broadcast") or {}
        bid = str(b.get("id"))
        if not bid: continue
        allids.add(bid)
        if bid in seen or bid in nv_have: continue
        seen[bid] = {
            "id": bid,
            "date": (b.get("expectedStartDate") or "")[:10],
            "time": (b.get("expectedStartDate") or "")[11:16],
            "title": b.get("title"),
            "status": b.get("broadcastStatus") or b.get("status") or "",
            "categoryId": b.get("categoryId"),
            "channel": ((b.get("channel") or {}).get("name")),
            "thumb": (b.get("imageUrl") or b.get("thumbnailImageUrl") or b.get("image")),
            "uri": b.get("uri") or b.get("linkUrl"),
            "products": [(p.get('name'), p.get('discountedPrice') or p.get('price')) for p in (it.get('products') or (b.get('products') or []))][:4],
            "raw_keys": list(b.keys()),
        }
print("\nNAVER total unique", len(allids), "have", len(allids & nv_have), "new (not in lives):", len(seen))
for k, v in sorted(seen.items(), key=lambda x: (x[1]["date"], x[1]["time"])):
    print("NV", k, v["date"], v["time"], v["status"], v["categoryId"], v["channel"], "|", (v["title"] or "")[:80], "|", v['products'])
json.dump(seen, open(W + "/nv_new.json", "w"), ensure_ascii=False, indent=1)
print("have-but-absent from timeline:", sorted(nv_have - allids))

kk = json.load(open(W + "/kk_cal_1226_08.json", encoding="utf-8"))
knew = {}.fromkeys([]) or {}
allkk={}
for key, data in kk.items():
    for c in (data.get("contents") or []):
        cid = str(c.get("liveContentId") or "")
        if not cid: continue
        s = str(c.get("liveStartAt") or "")
        allkk[cid]=c
        if cid in knew or cid in kk_have: continue
        cats = [p.get("storeName") for p in (c.get("mainProducts") or [])][:2]
        knew[cid] = {
            "id": cid,
            "date": "%s-%s-%s" % (s[0:4], s[4:6], s[6:8]),
            "time": "%s:%s" % (s[8:10], s[10:12]),
            "title": c.get("displayTitle"),
            "status": c.get("liveStatus"),
            "categoryName": c.get("categoryName"),
            "channel": c.get("channelName") or (cats[0] if cats else None),
            "thumb": c.get("imageUrl"),
            "tab": key,
        }
print("\nKAKAO total unique", len(allkk), "have", len(set(allkk)&kk_have), "new (not in lives):", len(knew))
for k, v in sorted(knew.items(), key=lambda x: (x[1]["date"], x[1]["time"])):
    c=allkk[k]
    prods=[(p.get('productName') or p.get('name'), p.get('discountedPrice') or p.get('price') or p.get('salePrice')) for p in (c.get('mainProducts') or [])][:3]
    print("KK", k, v["date"], v["time"], v["status"], v["categoryName"], v["tab"], "|", (v["title"] or "").replace("\n", " ")[:70], "|", v["channel"], "|", prods)
print("kakao have-but-absent:", sorted(kk_have - set(allkk)))
json.dump(knew, open(W + "/kk_new.json", "w"), ensure_ascii=False, indent=1)
json.dump(allkk, open(W + "/kk_all.json", "w"), ensure_ascii=False)
