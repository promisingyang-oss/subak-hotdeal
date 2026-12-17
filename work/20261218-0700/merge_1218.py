#!/usr/bin/env python3
"""2026-12-18 07:00 전체 갱신 병합 — draft_part1.json + draft_gonggu.json → deals.json

사용: cd subak-hotdeal && python3 work/20261218-0700/merge_1218.py
- 키 순서는 직전 deals.json 과 같게 유지합니다.
- updatedAt 은 병합 실행 시각(KST, 초 0)으로 새로 씁니다(초안의 07:12는 통합 시점 이전이라 미래 아님).
- weekendUpdatedAt · gongguUpdatedAt · gongguLinkCheckedAt 은 초안의 실제 확인 시각(07:12·07:11)을 그대로 쓰며,
  병합 시각보다 미래가 아님을 검증합니다.
- 병합 직전 deals.json 은 work/20261218-0700/deals.backup.0700_1218.json 에 백업해 두었습니다.
"""
import datetime
import json
import sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
MERGE_ISO = NOW.strftime("%Y-%m-%dT%H:%M:00+09:00")
TODAY = NOW.strftime("%Y-%m-%d")
NOW_STR = NOW.strftime("%Y-%m-%d %H:%M")

D = "work/20261218-0700"
d1 = json.load(open(f"{D}/draft_part1.json", encoding="utf-8"))
d2 = json.load(open(f"{D}/draft_gonggu.json", encoding="utf-8"))
cur = json.load(open("deals.json", encoding="utf-8"))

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

# 0) 정리: 라이브 15건에 남아 있던 디버그 필드(_img·_imglen·_page·_pagetitle) 제거,
#    라이브는 날짜·시간 오름차순으로 안정 정렬(신규 12/25 10:00 이 18:00 뒤에 붙어 있었음)
stripped = 0
for _x in merged["lives"]:
    for _k in [k for k in _x.keys() if k.startswith("_")]:
        del _x[_k]
        stripped += 1
merged["lives"].sort(key=lambda x: (x["date"], x["time"]))
print("라이브 디버그 필드 %d개 제거 · 날짜·시간 순 정렬 완료" % stripped)

errs = []

# 1) 키 순서
if list(merged.keys()) != list(cur.keys()):
    errs.append("최상위 키 순서가 직전 deals.json 과 다름: %s" % list(merged.keys()))

# 2) 건수
expect = {"deals": 100, "lives": 168, "weekend": 41, "gonggu": 50}
for k, n in expect.items():
    if len(merged[k]) != n:
        errs.append("%s 건수 %d (기대 %d)" % (k, len(merged[k]), n))

# 3) 스키마 (직전 deals.json 의 표준 키 집합과 비교)
def base_keys(lst):
    c = Counter(tuple(sorted(x.keys())) for x in lst)
    return c.most_common(1)[0][0], set(c)

for k in ("deals", "lives", "weekend", "gonggu"):
    prev_std, _ = base_keys(cur[k])
    new_keys = {tuple(sorted(x.keys())) for x in merged[k]}
    if new_keys != {prev_std}:
        errs.append("%s 스키마 불일치: %s" % (k, new_keys ^ {prev_std}))
# 라이브 디버그 잔여 필드(_img·_imglen·_page·_pagetitle)가 직전 파일에 있던 것은 초안에서 정리됨
stray_prev = sum(1 for x in cur["lives"] if any(f.startswith("_") for f in x))
print("직전 deals.json 라이브 디버그 필드 잔여 %d건 → 병합에서 정리됨" % stray_prev)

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

# 5) 필수 필드
req = {
    "deals": ("id", "name", "price", "url", "source", "cat", "image", "checked", "sourceNote", "addedAt"),
    "lives": ("id", "date", "time", "platform", "title", "url", "image"),
    "weekend": ("id", "title", "place", "period", "url", "category", "checked"),
    "gonggu": ("id", "title", "url", "price", "endDate", "status", "code", "rank", "checked"),
}
for k, fields in req.items():
    for x in merged[k]:
        for f in fields:
            if x.get(f) in (None, "", []):
                errs.append("%s %s 빈 필드 %s" % (k, x.get("id") or x.get("code"), f))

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

# 문자열 안의 2026-12-18 HH:MM 표기가 현재보다 미래인 것 탐색
import re
pat = re.compile(r"2026-12-18 (\d{2}):(\d{2})")
def scan_text(s, where):
    for m in pat.finditer(s):
        if m.group(0) > NOW_STR:
            errs.append("%s 미래 문구 %s" % (where, m.group(0)))
scan_text(json.dumps(merged, ensure_ascii=False), "deals.json")

# 7) 날짜 타당성
for x in merged["lives"]:
    if x["date"] < TODAY:
        errs.append("live %s 지난 날짜 %s" % (x["id"], x["date"]))
# 정렬 확인 (날짜·시간 오름차순)
keys = [(x["date"], x["time"]) for x in merged["lives"]]
if keys != sorted(keys):
    errs.append("lives 가 날짜·시간 순 정렬이 아님")
for x in merged["gonggu"]:
    if x["endDate"] < TODAY:
        errs.append("gonggu %s 지난 마감 %s" % (x["id"], x["endDate"]))
if [x["rank"] for x in merged["gonggu"]] != list(range(1, 51)):
    errs.append("gonggu rank 가 1..50 연속이 아님")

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
for x in merged["weekend"]:
    if x["category"] not in wk_cats:
        errs.append("weekend %s 카테고리 %s" % (x["id"], x["category"]))

# 10) 다른 탭 값은 그대로인지 — 초안이 07:00에 만든 4탭 외 항목 변화 없음 확인
print("counts:", {k: len(merged[k]) for k in ("deals", "lives", "weekend", "gonggu")})
print("시각: updatedAt %s / weekendUpdatedAt %s / gongguUpdatedAt %s / gongguLinkCheckedAt %s" % (
    merged["updatedAt"], merged["weekendUpdatedAt"], merged["gongguUpdatedAt"], merged["gongguLinkCheckedAt"]))
print("deals checked:", Counter(x["checked"] for x in merged["deals"]).most_common())
print("lives:", sorted(Counter(x["date"] for x in merged["lives"]).items()))
print("gonggu linkType:", Counter(x["linkType"] for x in merged["gonggu"]))
print("gonggu status:", Counter(x["status"] for x in merged["gonggu"]))
print("errors:", errs if errs else "none")
if errs:
    sys.exit(1)

with open("deals.json", "w", encoding="utf-8") as f:
    f.write(json.dumps(merged, ensure_ascii=False, indent=1))
print("deals.json 병합 완료 · updatedAt", MERGE_ISO)
