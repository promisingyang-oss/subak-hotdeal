#!/usr/bin/env python3
"""checked 시각 정정: 실제 확인은 22:03~22:16 사이에 순서대로 이뤄졌다.
적용 스크립트가 매긴 22:19~22:25 는 미래 시각이므로 실제 순서에 맞춰 다시 매긴다.
"""
import json
import re
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))

ORDER = [
    ("new-20261201-01", "22:04"),
    ("new-20261208-4", "22:04"),
    ("new-20261203-05", "22:05"),
    ("new-20261129-37", "22:05"),
    ("new-20261130-14", "22:05"),
    ("new-20261209-3", "22:06"),
    ("new-20261209-1", "22:06"),
    ("new-20261130-09", "22:06"),
    ("new-20261207-02", "22:07"),
    ("new-20261129-34", "22:07"),
    ("new-20261204-03", "22:07"),
    ("new-20261129-26", "22:08"),
    ("new-20261203-02", "22:09"),
    ("new-20261129-10", "22:09"),
    ("new-20261129-08", "22:10"),
    ("new-20261203-06", "22:10"),
    ("coupang-new-05", "22:10"),
    ("new-20261202-07", "22:11"),
    ("new-20261202-02", "22:11"),
    ("new-20261208-1", "22:11"),
    ("new-20261204-01", "22:12"),
    ("new-20261129-30", "22:12"),
    ("new-20261201-10", "22:12"),
    ("new-20261129-20", "22:12"),
    ("new-20261129-18", "22:13"),
    ("new-20261202-08", "22:13"),
    ("new-20261129-06", "22:13"),
    ("meokkaebi-05", "22:13"),
    ("new-20261207-03", "22:13"),
    ("new-20261210-1", "22:14"),
    ("new-20261202-06", "22:14"),
    ("new-20261208-2", "22:15"),
    ("ggomayongpum-02", "22:15"),
    ("ggomaggokka-01", "22:15"),
]

now = datetime.now(KST)
data = json.load(open("deals.json", encoding="utf-8"))
m = {d["id"]: d for d in data["deals"]}
for iid, hm in ORDER:
    it = m[iid]
    it["checked"] = f"2026-12-10 {hm}"
    it["sourceNote"] = re.sub(r"2026-12-10 22:\d\d 재확인", f"2026-12-10 {hm} 재확인", it["sourceNote"])
data["updatedAt"] = now.replace(second=0, microsecond=0).isoformat()
with open("deals.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("now", now.strftime("%Y-%m-%d %H:%M:%S"), "updatedAt", data["updatedAt"])
from collections import Counter
print(Counter(d["checked"][:16] for d in data["deals"]).most_common(12))
# 미래 시각 검사
future = [d["id"] for d in data["deals"] if d["checked"] > now.strftime("%Y-%m-%d %H:%M")]
print("future checked:", future)
