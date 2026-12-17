#!/usr/bin/env python3
"""2026-12-17 15시 회차: 라이브 편성표 보충 + 시작 지난 방송 제거."""
import json, datetime, re, urllib.request

W = "/workspace/subak-hotdeal/work/20261217-1500/live"
KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST).replace(tzinfo=None)
print("NOW", NOW)

d = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
lives = d["lives"]
have_ids = {l["id"] for l in lives}
have_urls = {l["url"] for l in lives}

def img_ok(u):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://shoppinglive.naver.com/"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200
    except Exception as e:
        return False

# ---- Naver 3 ----
nv_add = [
    dict(id=2096628, date="2026-12-22", time="10:30",
         title="[블루밍x크리스마스특가]❤️올리브오일/레몬즙 +N포인트 5만",
         tag="지금주문 내일도착 · 특가",
         note="순수식품 · 올리브오일·레몬즙 특가 편성(상품 13종) · N포인트 5만 · 12/22 23:59까지 혜택플러스",
         image="https://g-selected.pstatic.net/MjAyNjEyMTZfMjM5/MDAxNzk3MzgzMjQ0MDkx.3V8UFz2PcYAY7-1eYrrHvPHivQoOYzYK44rKZYnFW5kg.G-cb90RbnDE0sNfjqaGIlveNfkaBLqF2zu2crvL4H0Yg.JPEG/image.jpg?type=w600_q90"),
    dict(id=2089244, date="2026-12-22", time="19:00",
         title="[블루밍][올록담] 올리브3 올해 마지막 라이브 upto 85%🎁🎄",
         tag="올리브오일 최대 85% · 오직 라이브에서만",
         note="올록담 · 올리브3 올해 마지막 라이브(상품 5종+구성 6종) · 최대 85% 할인",
         image="https://g-selected.pstatic.net/MjAyNjEyMTRfMjk2/MDAxNzk3MjIzNDQyNjI5.LvaLSRuN_tUXSPw2XoopbS0cs0dOzYkJqiiskOosn5sg.qzHqAS1_OuOkSnJg65xVQWz3LxkTYivqTT-3O_97_uUg.JPEG/image.jpg?type=w600_q90"),
    dict(id=2118777, date="2026-12-22", time="19:00",
         title="[쌍계명차] 신상 론칭! 시그니처 라인 11종",
         tag="신상 시그니처 라인 11종 · N포인트 5만",
         note="쌍계명차 · 시그니처 라인 11종 신상 론칭전(상품 17종) · 12/22 23:59까지 혜택플러스",
         image="https://g-selected.pstatic.net/MjAyNjEyMTdfMTI1/MDAxNzk3NDcxMjU2OTEz.iyR5hdPYyRVEFztKUmDUrlqJoMXtvMwg_Cir27ucFi0g.tzv43CZD1yNKhqre8eiq6KZrhFU2GjgoBA31eZeLNIkg.JPEG/image.jpg?type=w600_q90"),
]
added = []
for a in nv_add:
    url = "https://shoppinglive.naver.com/livebridge/%d" % a["id"]
    lid = "lv-%s-%d" % (a["date"].replace("-", ""), a["id"])
    if lid in have_ids or url in have_urls:
        print("SKIP dup", lid); continue
    ok = img_ok(a["image"])
    print("naver", lid, "img", ok)
    if not ok: continue
    added.append({"id": lid, "date": a["date"], "time": a["time"], "platform": "네이버 쇼핑라이브",
                  "title": a["title"], "tag": a["tag"], "note": a["note"], "url": url, "image": a["image"]})

# ---- Kakao 9 ----
kk = json.load(open(W + "/kk_cal_1500.json", encoding="utf-8"))
by_id = {}
for key, data in kk.items():
    for c in (data.get("contents") or []):
        by_id[str(c.get("liveContentId"))] = c
kk_targets = ["62859", "62708", "62861", "63012", "62815", "62980", "62819", "62623", "62702"]
for cid in kk_targets:
    c = by_id.get(cid)
    if not c:
        print("MISS kakao", cid); continue
    st = c.get("liveStartAt")  # 20261223100000
    date = "%s-%s-%s" % (st[:4], st[4:6], st[6:8])
    time_ = "%s:%s" % (st[8:10], st[10:12])
    url = c.get("landingUrl") or ("https://shoppinglive.kakao.com/live/%s" % cid)
    lid = "lv-%s-%s" % (date.replace("-", ""), cid)
    if lid in have_ids or url in have_urls:
        print("SKIP dup", lid); continue
    p = (c.get("mainProducts") or [{}])[0]
    store = p.get("storeName") or ""
    pname = (p.get("name") or "").strip()
    op, sp = p.get("originalPrice"), p.get("groupDiscountedPrice") or p.get("discountedPrice")
    pct = p.get("discountedPercentage")
    price_txt = ""
    if sp:
        price_txt = "%s원" % format(sp, ",")
        if op and pct:
            price_txt = "%s원 → %s(%s%%)" % (format(op, ","), price_txt, pct)
        elif pct:
            price_txt = "%s(%s%%)" % (price_txt, pct)
    benefit = (c.get("mainBenefit") or "").replace("\n", " ").strip()
    title = (c.get("displayTitle") or "").replace("\n", " ").strip()
    note_parts = [x for x in [store, pname] if x]
    if price_txt: note_parts.append(price_txt)
    if benefit: note_parts.append(benefit)
    note = " · ".join(note_parts)
    tag = benefit if benefit else "알림받기"
    image = c.get("imageUrl") or c.get("coverImageUrl")
    ok = img_ok(image)
    print("kakao", lid, "img", ok, "|", title[:40])
    if not ok: continue
    added.append({"id": lid, "date": date, "time": time_, "platform": "카카오 쇼핑라이브",
                  "title": title, "tag": tag, "note": note, "url": url, "image": image})

# ---- 시작 지난 방송 제거 ----
removed = []
keep = []
for l in lives:
    try:
        dt = datetime.datetime.strptime(l["date"] + " " + l["time"], "%Y-%m-%d %H:%M")
    except Exception:
        keep.append(l); continue
    if dt <= NOW:
        removed.append((l["date"], l["time"], l["id"], l["title"][:50]))
    else:
        keep.append(l)

print("\nREMOVED", len(removed))
for r in sorted(removed): print("  ", r)

allv = keep + added
allv.sort(key=lambda x: (x["date"], x["time"], x["id"]))
d["lives"] = allv
json.dump(d, open("/workspace/subak-hotdeal/work/20261217-1500/deals.lives.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("added", len(added), "total lives", len(allv))
json.dump({"added": added, "removed": removed}, open(W + "/live_changes.json", "w"), ensure_ascii=False, indent=1)
