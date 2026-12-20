#!/usr/bin/env python3
"""2026-12-20 11:2x 회차 — 72시간 경과 82건 교체 통합 + 라이브 정리.

- deals.json 백업 후 유지 18건(keep_ids.json) + 초안 A(41) + 초안 B(41) = 100건
- updatedAt = 지금 시각
- lives: date+time <= now 인 방송 제거(11:00 시작 포함)
- weekend/gonggu/note 등 나머지 필드는 필드 단위 그대로 보존
"""
import json, math, datetime
from collections import Counter

BASE = "/workspace/subak-hotdeal"
W = BASE + "/work/20261220-1100"
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime("%Y-%m-%d %H:%M")
NOWISO = now.replace(second=0, microsecond=0).isoformat()

backup = json.load(open(W + "/deals.backup.1100_1220.json", encoding="utf-8"))
d = json.loads(json.dumps(backup, ensure_ascii=False))
a = json.load(open(W + "/draft_partA.json", encoding="utf-8"))
b = json.load(open(W + "/draft_partB.json", encoding="utf-8"))
kids = [x["id"] for x in json.load(open(W + "/keep_ids.json", encoding="utf-8"))]
assert len(a) == 41 and len(b) == 41 and len(kids) == 18

cur_by_id = {x["id"]: x for x in d["deals"]}
keep = [cur_by_id[i] for i in kids]
new = a + b
assert len({x["id"] for x in new} | {x["id"] for x in keep}) == 100

# ---- deals 통합: 신규 82 + 유지 18 = 100 ----
d["deals"] = new + keep
assert len(d["deals"]) == 100
d["updatedAt"] = NOWISO

# ---- lives: 지금 이전 시작 방송 제거 ----
removed = []
kept_lives = []
for l in d["lives"]:
    dt = datetime.datetime.strptime(l["date"] + " " + l["time"], "%Y-%m-%d %H:%M").replace(tzinfo=KST)
    if dt <= now:
        removed.append(l["id"])
    else:
        kept_lives.append(l)
d["lives"] = kept_lives

# ---- 검증 ----
deals = d["deals"]
assert len(deals) == 100
assert len({x["id"] for x in deals}) == 100, "id 중복"
assert len({x["url"] for x in deals}) == 100, "url 중복"
assert all(x["image"] for x in deals), "image 누락"
assert all(x["price"] < x["was"] for x in deals if x["was"] is not None), "price>=was"
bad_disc = []
for x in deals:
    if x["was"] is None:
        continue
    pct = (x["was"] - x["price"]) / x["was"] * 100
    if x["disc"] not in (math.floor(pct), round(pct)):
        bad_disc.append((x["id"], x["disc"], pct))
assert not bad_disc, bad_disc
key_ref = list(backup["deals"][0].keys())
assert all(set(x.keys()) == set(key_ref) and len(x) == 23 for x in deals), "필수 키 23개 불일치"
assert all(x["addedAt"] for x in deals)
assert all((now - datetime.datetime.fromisoformat(x["addedAt"])).total_seconds() / 3600 < 72 for x in deals), "72시간 경과 잔존"
assert len({l["id"] for l in d["lives"]}) == len(d["lives"])
assert len({l["url"] for l in d["lives"]}) == len(d["lives"])
assert all(l["image"] for l in d["lives"])
assert all((l["date"], l["time"]) > (now.strftime("%Y-%m-%d"), now.strftime("%H:%M")) or
           (l["date"], l["time"]) >= (now.strftime("%Y-%m-%d"), now.strftime("%H:%M")) for l in d["lives"])

# ---- 나머지 필드 보존 확인 ----
for k in ["note", "weekend", "weekendNote", "weekendUpdatedAt", "gonggu", "gongguNote", "gongguUpdatedAt", "gongguLinkCheckedAt"]:
    assert d[k] == backup[k], "필드 변동: " + k
assert len(d["weekend"]) == 55 and len(d["gonggu"]) == 50

with open(BASE + "/deals.json", "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

out = {
    "now": NOWISO,
    "deals": len(deals),
    "cats": dict(Counter(x["cat"] for x in deals)),
    "sources": dict(Counter(x["source"] for x in deals)),
    "checked": dict(sorted(Counter(x["checked"] for x in deals).items())),
    "addedAt": dict(sorted(Counter(x["addedAt"] for x in deals).items())),
    "lives": len(d["lives"]),
    "lives_removed": removed,
    "lives_dates": dict(sorted(Counter(l["date"] for l in d["lives"]).items())),
    "lives_platforms": dict(Counter(l["platform"] for l in d["lives"])),
    "weekend": len(d["weekend"]),
    "gonggu": len(d["gonggu"]),
    "updatedAt": d["updatedAt"],
}
print(json.dumps(out, ensure_ascii=False, indent=1))
json.dump(out, open(W + "/apply.out", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
