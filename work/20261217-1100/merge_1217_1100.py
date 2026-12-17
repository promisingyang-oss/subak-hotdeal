#!/usr/bin/env python3
"""2026-12-17 11시 전면 교체 통합.

- deals.json 에서 addedAt 기준 72시간 미만(11건)만 유지
- work/refresh_partA.json(45) + work/refresh_partB.json(44) 를 합쳐 100건 구성
- lives/weekend/gonggu 및 각 note·UpdatedAt·gongguLinkCheckedAt 은 그대로 보존
- updatedAt 은 실행 시각으로 설정
"""
import json
import datetime
import os
import shutil

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # subak-hotdeal
NOW = datetime.datetime.now().replace(tzinfo=None)

def parse_iso(s):
    return datetime.datetime.fromisoformat(s).replace(tzinfo=None)

def age_hours(it):
    return (NOW - parse_iso(it["addedAt"])).total_seconds() / 3600


def main():
    dp = os.path.join(BASE, "deals.json")
    with open(dp, encoding="utf-8") as f:
        cur = json.load(f)

    keep, old = [], []
    for it in cur["deals"]:
        (keep if age_hours(it) < 72 else old).append(it)
    print("현재 %d건 → 유지(<72h) %d건 · 제외(>=72h) %d건" % (len(cur["deals"]), len(keep), len(old)))

    here = os.path.join(BASE, "work", "20261217-1100")
    with open(os.path.join(here, "refresh_partA.json"), encoding="utf-8") as f:
        a = json.load(f)
    with open(os.path.join(here, "refresh_partB.json"), encoding="utf-8") as f:
        b = json.load(f)
    print("파트A %d건 · 파트B %d건" % (len(a), len(b)))

    new_deals = keep + a + b
    assert len(new_deals) == 100, len(new_deals)

    # newest first (addedAt desc, 안정 정렬)
    new_deals.sort(key=lambda x: parse_iso(x["addedAt"]), reverse=True)

    out = {}
    for k, v in cur.items():
        out[k] = v
    out["deals"] = new_deals
    out["updatedAt"] = NOW.replace(second=0, microsecond=0).strftime("%Y-%m-%dT%H:%M:00+09:00")

    # 백업
    bak = os.path.join(here, "deals.backup.1100_1217.json")
    shutil.copyfile(dp, bak)
    with open(dp, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("deals.json 기록 완료 · updatedAt %s · 백업 %s" % (out["updatedAt"], bak))
    print("보존 확인: lives %d · weekend %d · gonggu %d · weekendUpdatedAt %s · gongguUpdatedAt %s · gongguLinkCheckedAt %s"
          % (len(out["lives"]), len(out["weekend"]), len(out["gonggu"]),
             out["weekendUpdatedAt"], out["gongguUpdatedAt"], out["gongguLinkCheckedAt"]))


if __name__ == "__main__":
    main()
