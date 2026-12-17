#!/usr/bin/env python3
"""2026-12-17 14시 회차: 순환 25건 checked 갱신(전건 가격·재고 일치) + 라이브 14:00 시작분 제거."""
import json, datetime, shutil

D = "/workspace/subak-hotdeal/deals.json"
d = json.load(open(D, encoding="utf-8"))

CHECKED = "2026-12-17 14:09"
IDS = """new-20261217-b32 new-20261217-b33 new-20261217-b34 new-20261217-b35 new-20261217-b36
new-20261217-b37 new-20261217-b38 new-20261217-b39 new-20261217-b40 new-20261217-b41
new-20261217-b42 new-20261217-b43 new-20261217-b44 new-20261217-a12 new-20261217-a13
new-20261217-a14 new-20261217-a15 new-20261217-a16 new-20261217-a17 new-20261217-a18
new-20261217-a24 new-20261217-a25 new-20261217-a26 new-20261217-a27 new-20261217-a28""".split()

by_id = {x["id"]: x for x in d["deals"]}
for i in IDS:
    by_id[i]["checked"] = CHECKED

# 라이브: 시작 지난 방송 제거 (14:00 겨울 유아내복 등), 라이브 1건 제거
NOW = datetime.datetime(2026, 12, 17, 14, 12)
removed = []
keep = []
for x in d["lives"]:
    dt = datetime.datetime.strptime(x["date"] + " " + x["time"], "%Y-%m-%d %H:%M")
    (removed if dt <= NOW else keep).append(x)
d["lives"] = keep
print("removed lives:", [(x["date"], x["time"], x["id"], x["title"][:30]) for x in removed])

d["updatedAt"] = "2026-12-17T14:12:00+09:00"
json.dump(d, open(D, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("deals", len(d["deals"]), "lives", len(d["lives"]), "updatedAt", d["updatedAt"])
