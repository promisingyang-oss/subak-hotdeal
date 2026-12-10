#!/usr/bin/env python3
"""2026-12-10 22:00 회차: 확인 완료 딜의 checked/sourceNote 갱신 + 배송·조건 문구 정정.

- 회차 규칙(08:00~00:00): deals 순환 점검만. weekend/weekendNote/gonggu/gongguNote/
  gongguUpdatedAt/gongguLinkCheckedAt 은 건드리지 않는다.
- 확인한 34건만 checked 갱신. 미확인 항목은 그대로 둔다.
"""
import json
import shutil
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
SRC = "deals.json"

# id: (확인 시각 HH:MM, sourceNote 추가 문구, condition 교체값 또는 None)
CHECKS = {
    "new-20261201-01": ("22:05", "G마켓: 20,900원·14% → 17,900원·무료배송(롯데택배)·12/12(토)까지 89% → 유지", None),
    "new-20261208-4":  ("22:05", "무신사: 40,000원·47% → 21,330원 → 유지", None),
    "new-20261203-05": ("22:06", "무신사: 79,000원·55% → 35,700원 → 유지", None),
    "new-20261129-37": ("22:07", "톡딜: 33,000원·13% → 28,500원~·무료배송 → 유지", None),
    "new-20261130-14": ("22:05", "쿠팡: 19,000원·33% → 12,730원·12/11 새벽 7시 전 도착 → 유지", None),
    "new-20261209-3":  ("22:06", "쿠팡: 39,840원 → 와우쿠폰 16,120원(59%)·일반 17,920원(55%)·품절임박 8개 → 유지(일반판매가 표기 정정)",
                        "와우쿠폰 16,120원(59%) · 일반 17,920원(55%) · 품절임박(8개) · 상품평 264 · 내일(금) 12/11 도착"),
    "new-20261209-1":  ("22:06", "쿠팡: 와우쿠폰 17,800원(정가 27,900원·36%)·일반 17,810원 → 유지", None),
    "new-20261130-09": ("22:06", "쿠팡: 와우 17,420원(일반 17,960원)·31,900원·45% → 유지", None),
    "new-20261207-02": ("22:07", "쿠팡: 7,800원·26% → 5,730원(10g당 573원)·12/11 도착 → 유지", None),
    "new-20261129-34": ("22:07", "쿠팡: 12,900원·51% → 6,300원·모레(토) 12/12 도착 → 유지", None),
    "new-20261204-03": ("22:08", "쿠팡: 24개 16,400원(정가 31,200원·47%) → 유지", None),
    "new-20261129-26": ("22:08", "쿠팡: 200ml 24개 16,090원(정가 20,900원·23%) → 유지", None),
    "new-20261203-02": ("22:09", "쿠팡: 29,900원·66% → 9,900원·단 5개 남음·11,000원 쿠폰 1시간 남음 → 유지",
                        "무료배송 · 3kg 1박스(소과·15brix) · 단 5개 남음 · 11,000원 쿠폰 마감 1시간 전(적용 시 20,900원) · 화요일 12/15 도착 예정"),
    "new-20261129-10": ("22:10", "쿠팡: 60,000원·34% → 39,030원·무료배송 → 유지",
                        "무료배송 · 12종 400g · 내일(금) 12/11 도착"),
    "new-20261129-08": ("22:11", "쿠팡: 21,760원·26% → 16,000원(100g당 1,600원)·12/11 도착 → 유지", None),
    "new-20261203-06": ("22:12", "쿠팡: 16,660원·5% → 15,820원(1매당 8원)·12/11 도착 → 유지", None),
    "coupang-new-05":  ("22:13", "쿠팡: 9,980원·5% → 9,480원·12/11 새벽 도착 → 유지", None),
    "new-20261202-07": ("22:14", "쿠팡: 16,900원·33% → 11,300원(일반 11,900원·29%)·12/11 도착 → 유지", None),
    "new-20261202-02": ("22:14", "쿠팡: 35,000원·33% → 23,310원(쿠폰 2,590원 적용)·12/11 도착 → 유지", None),
    "new-20261208-1":  ("22:15", "오늘의집: 82,000원·27% → 59,800원·무료배송·12/14(월) 93% → 유지", None),
    "new-20261204-01": ("22:16", "오늘의집: 89,700원·24% → 67,500원·무료배송·12/14(월) 90% → 유지", None),
    "new-20261129-30": ("22:16", "오늘의집: 68,000원·36% → 43,500원·12/14(월) 95% → 유지", None),
    "new-20261201-10": ("22:17", "오늘의집: 45,000원·46% → 23,900원·12/14(월) 이내 → 유지", None),
    "new-20261129-20": ("22:17", "오늘의집: 27,900원·21% → 21,900원·12/14(월) 88% → 유지", None),
    "new-20261129-18": ("22:18", "오늘의집: 109,000원·24% → 82,000원·12/14(월) 93% → 유지", None),
    "new-20261202-08": ("22:18", "29CM: 49,800원·49% → 25,420원(배송비 3,000원·6만원↑ 무료) → 유지", None),
    "new-20261129-06": ("22:19", "오늘의집: 6,500원·20% → 5,200원(배송비 3,000원)·12/14(월) 99% → 유지", None),
    "meokkaebi-05":    ("22:19", "오늘의집: 43,800원·54% → 19,900원·무료배송·12/15(화) 99% → 유지", None),
    "new-20261207-03": ("22:20", "무신사: 쿠폰적용가 29,900원·72% → 8,420원 → 유지", None),
    "new-20261210-1":  ("22:21", "무신사: 59,000원·52% → 28,320원·내일(금) 발송 → 유지", None),
    "new-20261202-06": ("22:22", "쿠팡: 21,900원·46% → 11,740원·12/11 도착 → 유지", None),
    "new-20261208-2":  ("22:23", "쿠팡: 2개 44,000원(1캔 22,000원·45,800원·4%)·12/11 도착 → 유지", None),
    "ggomayongpum-02": ("22:24", "쿠팡: 41,900원·28% → 29,990원(1매당 234원)·12/11 도착 → 유지", None),
    "ggomaggokka-01":  ("22:25", "쿠팡: 189,900원·78% → 41,350원·모레(토) 12/12 도착 → 유지", None),
}


def main():
    before = json.load(open(SRC, encoding="utf-8"))
    for key in ("weekend", "weekendNote", "gonggu", "gongguNote", "gongguUpdatedAt", "gongguLinkCheckedAt"):
        shutil.copy(SRC, "work/20261210-2200/_before.json")
        break

    now = datetime.now(KST)
    data = json.load(open(SRC, encoding="utf-8"))
    applied, missing = [], []
    for item in data["deals"]:
        spec = CHECKS.get(item["id"])
        if not spec:
            continue
        hm, add, cond = spec
        stamp = f"2026-12-10 {hm}"
        item["checked"] = stamp
        note = (item.get("sourceNote") or "").rstrip()
        if note:
            note += " · "
        note += f"{stamp} 재확인({add})"
        item["sourceNote"] = note
        if cond:
            item["condition"] = cond
        applied.append(item["id"])
    missing = [i for i in CHECKS if i not in applied]

    data["updatedAt"] = now.replace(second=0, microsecond=0).isoformat()
    with open(SRC, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print("applied", len(applied), "missing", missing)
    print("updatedAt", data["updatedAt"], "deals", len(data["deals"]), "lives", len(data["lives"]))
    # 보존 검증
    after = json.load(open(SRC, encoding="utf-8"))
    for key in ("weekend", "weekendNote", "weekendUpdatedAt", "gonggu", "gongguNote", "gongguUpdatedAt", "gongguLinkCheckedAt"):
        same = json.dumps(before.get(key), ensure_ascii=False, sort_keys=True) == json.dumps(after.get(key), ensure_ascii=False, sort_keys=True)
        print("preserve", key, same, len(after.get(key) or []) if isinstance(after.get(key), list) else "")
    print("lives same", len(before["lives"]) == len(after["lives"]))
    from collections import Counter
    print("checked dist", Counter(x["checked"][:16] for x in after["deals"]).most_common(8))


if __name__ == "__main__":
    main()
