#!/usr/bin/env python3
"""2026-12-16 07:00 회차 — draft_part1.json + draft_gonggu.json → deals.json 병합.

사용: cd subak-hotdeal && python3 work/20261216-0700/merge_drafts.py
- 키 순서는 직전 deals.json 과 같게 유지합니다.
- updatedAt 은 병합 시각(실제 시각, 미래 금지)으로 새로 씁니다.
- 병합 직전 값은 work/20261216-0700/deals.before_full.json 에 미리 백업해 두었습니다.
"""
import datetime
import json

KST = datetime.timezone(datetime.timedelta(hours=9))
ts = datetime.datetime.now(KST).replace(microsecond=0).isoformat()

d1 = json.load(open("work/draft_part1.json", encoding="utf-8"))
d2 = json.load(open("work/draft_gonggu.json", encoding="utf-8"))
cur = json.load(open("deals.json", encoding="utf-8"))

merged = {}
merged["updatedAt"] = ts                       # 병합 시각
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

assert list(merged.keys()) == list(cur.keys()), "키 순서가 직전 파일과 다릅니다"
print("counts:", {k: len(merged[k]) for k in ("deals", "lives", "weekend", "gonggu")})
with open("deals.json", "w", encoding="utf-8") as f:
    f.write(json.dumps(merged, ensure_ascii=False, indent=1))
print("deals.json 병합 완료 · updatedAt", ts)
