#!/usr/bin/env python3
"""2026-12-24 07:00 전체 갱신 병합 — draft_part1.json + draft_gonggu.json → deals.json

사용: cd subak-hotdeal && python3 work/20261224-0700/merge_1224.py
- 키 순서는 직전 deals.json 과 같게 유지합니다.
- updatedAt 은 병합 실행 시각(KST, 초 0)으로 새로 씁니다.
- weekendUpdatedAt · gongguUpdatedAt · gongguLinkCheckedAt 은 초안의 실제 확인 시각을 그대로 쓰며,
  병합 시각보다 미래가 아님을 검증합니다.
- 병합 직전 deals.json 은 work/20261224-0700/deals.backup.0700_1224.json 에 백업합니다.
"""
import datetime
import json
import os
import re
import sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
MERGE_ISO = NOW.strftime("%Y-%m-%dT%H:%M:00+09:00")
TODAY = NOW.strftime("%Y-%m-%d")
NOW_STR = NOW.strftime("%Y-%m-%d %H:%M")

D = "work/20261224-0700"
d1 = json.load(open("work/draft_part1.json", encoding="utf-8"))
d2 = json.load(open("work/draft_gonggu.json", encoding="utf-8"))
cur = json.load(open("deals.json", encoding="utf-8"))

bak_path = f"{D}/deals.backup.0700_1224.json"
if os.path.exists(bak_path):
    print("백업 이미 존재:", bak_path)
else:
    with open(bak_path, "w", encoding="utf-8") as f:
        f.write(json.dumps(cur, ensure_ascii=False, indent=1))
    print("백업 저장:", bak_path)

merged = {}
merged["updatedAt"] = MERGE_ISO
merged["note"] = d1["note"]
merged["deals"] = d1["deals"]
merged["lives"] = d1["lives"]
merged["weekend"] = d1["weekend"]
merged["weekendNote"] = d1["weekendNote"]
merged["weekendUpdatedAt"] = d1["weekendUpdatedAt"]
merged["gonggu"] = d2["gonggu"]
merged["gongguNote"] = d2["gongguNote"]
merged["gongguUpdatedAt"] = d2["gongguUpdatedAt"]
merged["gongguLinkCheckedAt"] = d2["gongguLinkCheckedAt"]

errs = []

# 0) 정리: 라이브 디버그 필드 잔여 확인 제거
stripped = 0
for _x in merged["lives"]:
    for _k in [k for k in _x.keys() if k.startswith("_")]:
        del _x[_k]
        stripped += 1
print("라이브 디버그 필드 %d개 제거" % stripped)

# 0-1) 라이브 정렬: 날짜·시각 오름차순(같은 시각은 원래 순서 유지). 초안에도 같이 반영.
_before = [(x["date"], x["time"]) for x in d1["lives"]]
if _before != sorted(_before):
    merged["lives"].sort(key=lambda x: (x["date"], x["time"]))
    d1["lives"].sort(key=lambda x: (x["date"], x["time"]))
    with open("work/draft_part1.json", "w", encoding="utf-8") as _f:
        _f.write(json.dumps(d1, ensure_ascii=False, indent=1))
    print("라이브 날짜·시각 순으로 정렬(초안·병합본)")

# 1) 키 순서
if list(merged.keys()) != list(cur.keys()):
    errs.append("최상위 키 순서가 직전 deals.json 과 다름: %s" % list(merged.keys()))

# 2) 건수
expect = {"deals": 100, "lives": 65, "weekend": 78, "gonggu": 50}
for k, n in expect.items():
    if len(merged[k]) != n:
        errs.append("%s 건수 %d (기대 %d)" % (k, len(merged[k]), n))

# 3) 스키마
def base_keys(lst):
    c = Counter(tuple(sorted(x.keys())) for x in lst)
    return c.most_common(1)[0][0]

for k in ("deals", "lives", "weekend", "gonggu"):
    prev_std = base_keys(cur[k])
    new_keys = {tuple(sorted(x.keys())) for x in merged[k]}
    if new_keys != {prev_std}:
        errs.append("%s 스키마 불일치: %s" % (k, new_keys ^ {prev_std}))

# 4) 중복
for k in ("deals", "lives", "weekend", "gonggu"):
    ids = [x["id"] for x in merged[k]]
    if len(ids) != len(set(ids)):
        dup = [i for i, n in Counter(ids).items() if n > 1]
        errs.append("%s id 중복: %s" % (k, dup))
for k in ("deals", "lives", "weekend"):
    urls = [x["url"] for x in merged[k]]
    if len(urls) != len(set(urls)):
        dup = [u for u, n in Counter(urls).items() if n > 1]
        errs.append("%s url 중복: %s" % (k, dup[:5]))
codes = [x["code"] for x in merged["gonggu"]]
if len(codes) != len(set(codes)):
    errs.append("gonggu code 중복")
fb = [x["url"] for x in merged["gonggu"] if x["linkType"] != "instagram_profile"]
if len(fb) != len(set(fb)):
    errs.append("gonggu 09now 폴백 url 중복")

# 5) 필수 필드
req = {
    "deals": ("id", "name", "price", "url", "source", "cat", "image", "checked", "sourceNote", "addedAt"),
    "lives": ("id", "date", "time", "platform", "title", "url", "image"),
    "weekend": ("id", "title", "place", "period", "url", "category", "checked"),
    "gonggu": ("id", "title", "url", "price", "endDate", "status", "code", "rank", "checked", "image"),
}
for k, fields in req.items():
    for x in merged[k]:
        for f in fields:
            if x.get(f) in (None, "", []):
                errs.append("%s %s 빈 필드 %s" % (k, x.get("id") or x.get("code"), f))

# 5-1) 이미지 누락
print("이미지 누락: deals", sum(1 for x in merged["deals"] if not x.get("image")),
      "· lives", sum(1 for x in merged["lives"] if not x.get("image")),
      "· gonggu", sum(1 for x in merged["gonggu"] if not x.get("image")),
      "· weekend", sum(1 for x in merged["weekend"] if not x.get("image")),
      "(직전 주말 누락", sum(1 for x in cur["weekend"] if not x.get("image")), "— 기존 항목)")
for k in ("deals", "lives", "gonggu"):
    miss = [x["id"] for x in merged[k] if not x.get("image")]
    if miss:
        errs.append("%s 이미지 누락: %s" % (k, miss))
new_wk_imgs = [x for x in merged["weekend"] if x["id"] not in {y["id"] for y in cur["weekend"]} and not x.get("image")]
if new_wk_imgs:
    errs.append("신규 weekend 이미지 누락: %s" % [x["id"] for x in new_wk_imgs])
old_missing = {x["id"] for x in cur["weekend"] if not x.get("image")}
new_missing = {x["id"] for x in merged["weekend"] if not x.get("image")}
if not new_missing <= old_missing:
    errs.append("주말 기존 누락 외 새 이미지 누락: %s" % sorted(new_missing - old_missing))

# 5-2) 신규 주말 로컬 이미지 존재
for x in merged["weekend"]:
    img = x.get("image") or ""
    if img.startswith("images/") and not os.path.exists(img):
        errs.append("weekend %s 로컬 이미지 파일 없음: %s" % (x["id"], img))

# 6) 시각 — 미래 시각 금지
iso_limits = {
    "updatedAt": merged["updatedAt"],
    "weekendUpdatedAt": merged["weekendUpdatedAt"],
    "gongguUpdatedAt": merged["gongguUpdatedAt"],
    "gongguLinkCheckedAt": merged["gongguLinkCheckedAt"],
}
for name, val in iso_limits.items():
    if val > NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"):
        errs.append("%s 가 병합 시각보다 미래: %s" % (name, val))
for x in merged["deals"]:
    if x["checked"] > NOW_STR:
        errs.append("deal %s 미래 checked %s" % (x["id"], x["checked"]))
    if x["addedAt"] > NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"):
        errs.append("deal %s 미래 addedAt %s" % (x["id"], x["addedAt"]))
for x in merged["weekend"]:
    if x["checked"] > NOW_STR:
        errs.append("weekend %s 미래 checked %s" % (x["id"], x["checked"]))
for x in merged["gonggu"]:
    if x["checked"] > NOW_STR:
        errs.append("gonggu %s 미래 checked %s" % (x["id"], x["checked"]))

pat = re.compile(r"2026-12-24 (\d{2}):(\d{2})")
def scan_text(s, where):
    for m in pat.finditer(s):
        if m.group(0) > NOW_STR:
            errs.append("%s 미래 문구 %s" % (where, m.group(0)))
scan_text(json.dumps(merged, ensure_ascii=False), "deals.json")

# 7) 날짜 타당성 / 72시간 경과
for x in merged["lives"]:
    if x["date"] < TODAY:
        errs.append("live %s 지난 날짜 %s" % (x["id"], x["date"]))
    if x["date"] == TODAY and x["time"] <= NOW.strftime("%H:%M"):
        errs.append("live %s 이미 시작 %s %s" % (x["id"], x["date"], x["time"]))
keys = [(x["date"], x["time"]) for x in merged["lives"]]
if keys != sorted(keys):
    errs.append("lives 가 날짜·시간 순 정렬이 아님")
for x in merged["gonggu"]:
    if x["endDate"] < TODAY:
        errs.append("gonggu %s 지난 마감 %s" % (x["id"], x["endDate"]))
if [x["rank"] for x in merged["gonggu"]] != list(range(1, 51)):
    errs.append("gonggu rank 가 1..50 연속이 아님")

cut72 = (NOW - datetime.timedelta(hours=72)).strftime("%Y-%m-%dT%H:%M:%S+09:00")
old72 = [(x["id"], x["addedAt"]) for x in merged["deals"] if x["addedAt"] < cut72]
if old72:
    errs.append("72시간 경과 deal: %s" % old72)

# 8) 핫딜 가격 산식
for x in merged["deals"]:
    if x.get("was") and x["price"] >= x["was"]:
        errs.append("deal %s price >= was" % x["id"])
    if x.get("was"):
        exp = int((1 - x["price"] / x["was"]) * 100)
        if x["disc"] not in (exp, exp + 1):
            errs.append("deal %s disc 불일치 %s vs %s" % (x["id"], x["disc"], exp))

# 9) 주말 카테고리 유효값
wk_cats = {"전시·체험", "팝업", "도서관·박물관", "공원·자연", "겨울축제"}
bad_cat = sorted({x["category"] for x in merged["weekend"]} - wk_cats)
print("weekend categories:", sorted({x["category"] for x in merged["weekend"]}))
if bad_cat:
    print("주의: 새 weekend 카테고리 값:", bad_cat)

print("counts:", {k: len(merged[k]) for k in ("deals", "lives", "weekend", "gonggu")})
print("시각: updatedAt %s / weekendUpdatedAt %s / gongguUpdatedAt %s / gongguLinkCheckedAt %s" % (
    merged["updatedAt"], merged["weekendUpdatedAt"], merged["gongguUpdatedAt"], merged["gongguLinkCheckedAt"]))
print("deals checked:", Counter(x["checked"] for x in merged["deals"]).most_common())
print("deals source:", Counter(x["source"] for x in merged["deals"]).most_common())
print("deals cat:", Counter(x["cat"] for x in merged["deals"]).most_common())
print("lives:", sorted(Counter(x["date"] for x in merged["lives"]).items()))
print("lives platform:", Counter(x["platform"] for x in merged["lives"]))
print("weekend:", Counter(x["category"] for x in merged["weekend"]).most_common())
print("gonggu linkType:", Counter(x["linkType"] for x in merged["gonggu"]))
print("gonggu status:", Counter(x["status"] for x in merged["gonggu"]))
print("errors:", errs if errs else "none")
if errs:
    sys.exit(1)

with open("deals.json", "w", encoding="utf-8") as f:
    f.write(json.dumps(merged, ensure_ascii=False, indent=1))
print("deals.json 병합 완료 · updatedAt", MERGE_ISO)
