#!/usr/bin/env python3
"""2026-12-17 16시 회차: 라이브 편성표 — 시작 지난 방송 제거 + 신규 보충."""
import json, datetime, urllib.request

W = "/workspace/subak-hotdeal/work/20261217-1600/live"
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
    except Exception:
        return False


added = []
nv_add = [dict(
    id=2077476, date="2026-12-21", time="11:00",
    title="(블루밍) 다시 만나는 겨울 로트벡쉔! 라이브 특가",
    tag="60분 한정 구성별증정",
    note="로트벡쉔 코리아 · 어린이 액상 비타민·과일즙(바이탈 이뮨·이뮨 미니 등, 6개월~ 섭취) · 상품 15종 구성 · 60분 한정",
    image="https://g-selected.pstatic.net/MjAyNjEyMTRfMTEx/MDAxNzk3MjE5MDk1Njk1.Q8Cb6x0j-DjX8x3N82XsoGq14JizFC0dD-cktR6TCTIg.L6KXnpOiazR6Eglk6D6Xzcn9oOFoIoPtty40RWVlYE0g.JPEG/image.jpg?type=w600_q90",
)]
for a in nv_add:
    url = "https://shoppinglive.naver.com/livebridge/%d" % a["id"]
    lid = "lv-%s-%d" % (a["date"].replace("-", ""), a["id"])
    if lid in have_ids or url in have_urls:
        print("SKIP dup", lid)
        continue
    ok = img_ok(a["image"])
    print("naver", lid, "img", ok)
    if not ok:
        continue
    added.append({"id": lid, "date": a["date"], "time": a["time"], "platform": "네이버 쇼핑라이브",
                  "title": a["title"], "tag": a["tag"], "note": a["note"], "url": url, "image": a["image"]})

removed = []
keep = []
for l in lives:
    try:
        dt = datetime.datetime.strptime(l["date"] + " " + l["time"], "%Y-%m-%d %H:%M")
    except Exception:
        keep.append(l)
        continue
    if dt <= NOW:
        removed.append((l["date"], l["time"], l["id"], l["title"][:50]))
    else:
        keep.append(l)

print("REMOVED", len(removed))
for r in sorted(removed):
    print("  ", r)

allv = keep + added
allv.sort(key=lambda x: (x["date"], x["time"], x["id"]))
d["lives"] = allv
json.dump(d, open("/workspace/subak-hotdeal/work/20261217-1600/deals.lives.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("added", len(added), "total lives", len(allv))
json.dump({"added": added, "removed": removed}, open(W + "/live_changes.json", "w"), ensure_ascii=False, indent=1)
