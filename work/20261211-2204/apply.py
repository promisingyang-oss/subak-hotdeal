#!/usr/bin/env python3
"""2026-12-11 22:00 회차: 순환 35건(19:58 확인분) 재확인 반영 + 12/14 신규 라이브 2건 보충.

쿠팡은 이번 회차에 대부분 504로 막혀, 실제로 열린 항목만 checked를 갱신한다.
"""
import json

CHECKED = "2026-12-11 22:12"

# id -> (재확인 메모, 새 condition 또는 None)
RECHECK = {
    # 오늘의집 3
    "new-20261129-29": ("오늘의집: 19,900원·40% → 11,900원·특가·무료배송(제주/도서 5,000원)·리뷰 1,696·12/14(월) 출발·12/15(화) 이내 83% → 유지", None),
    "new-20261129-19": ("오늘의집: 49,000원·49% → 24,900원·특가·무료배송(제주/도서 4,000원)·12/14(월) 출발·12/15(화) 이내 95% → 유지", None),
    "meokkaebi-06": ("오늘의집: 22,200원·19% → 17,900원·무료배송(제주/도서 6,000원)·12/14(월) 출발 → 유지", None),
    # 무신사 4
    "new-20261201-07": ("무신사: 최저가 도전 표기 · 21,000원·39% → 12,900원·후기 20(5.0) → 유지", None),
    "new-20261201-08": ("무신사: 최저가 도전 표기 · 21,000원·39% → 12,900원·후기 47(4.8) → 유지", None),
    "new-20261129-25": ("무신사: 결산 빅세일 · 239,000원·50% → 120,340원 → 유지", None),
    "new-20261210-1": ("무신사 goods-detail API: finalPrice 28,320원(쿠폰가)·normalPrice 59,000원·52%·후기 4(4.3)·12/16(수) 도착 예정 → 유지", None),
    # G마켓 1
    "gmarket-new-01": ("G마켓: 28,180원·40% → 16,630원·배송비 3,000원(10만원↑ 무료·CJ)·오늘출발 마감·내일출발 예정 → 유지", None),
    # 쿠팡 4 (이번 회차에 실제로 열린 항목)
    "new-20261202-03": ("쿠팡: 22,900원·48% → 11,740원·상품평 366·로켓배송 19,800원↑ 무료·내일(토) 12/12 도착 → 유지", None),
    "new-20261202-04": ("쿠팡: 22,900원·48% → 11,740원·상품평 296·내일(토) 12/12 도착 → 유지", None),
    "new-20261201-04": ("쿠팡: 46,600원·58% → 19,350원(1개당 9,675원)·일반판매가 21,500원(53%)·상품평 659·내일(토) 12/12 도착 → 유지", None),
    "new-20261201-03": ("쿠팡: 98,000원·64% → 34,500원·상품평 317·무료배송(브로원)·내일(토) 12/12 도착 → 유지", None),
}

# 신규 라이브 (네이버 쇼핑라이브 12/14 키즈 캘린더에서 확인)
NEW_LIVES = [
    {
        "id": "lv-20261214-303",
        "date": "2026-12-14",
        "time": "10:30",
        "platform": "네이버 쇼핑라이브",
        "title": "[크리스마스 D-11] 한정판 굿즈 증정 이벤트 & 최대 50% 타임딜⏰",
        "tag": "알림받기 쿠폰 · 라이브 최대 50% 할인 + 홀리데이 최대 7만원 쿠폰",
        "note": "코코지하우스 · 하우스+아띠 8종 퍼펙트 패키지 23만원대 · 표담이 아띠 최대 혜택가 11,900원",
        "url": "https://shoppinglive.naver.com/livebridge/2087308",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTBfMjE2/MDAxNzk2ODkwNjc2NjAx.QaHnC0A8ptn2vofQe7PekzCCxiSbU3bkXsl1tGrDeLsg.GWUa5FX9C2ACaWs73MlgmjI14uRcLneC4zQyl7Hm5FIg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261214-304",
        "date": "2026-12-14",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍x홀리데이] 2026 순성 카시트&유모차 연말총결산 LIVE",
        "tag": "알림받기 쿠폰 · 라이브 소개 상품 사은품 1종 추가 · 전 상품 최대 64% 할인",
        "note": "빌리 카시트 450,000→328,000원 · 노바 420,000→209,000원 · 버디 프로 150,000→59,000원 · 미니고 유모차 450,000→280,000원",
        "url": "https://shoppinglive.naver.com/livebridge/2120717",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDlfMTQ3/MDAxNzk2Nzc0MTA5NDQ2.pL5IX--rPzsFGb6pJhHOPZDZjXG2aJb-zEivcYT_AEMg._G74yOIpn-uEn7soP8T_xSXrZYiBwUsJb1xhoKb7OWQg.PNG/image.png?type=w600_q90",
    },
]


def main():
    with open("deals.json", encoding="utf-8") as f:
        d = json.load(f)

    seen = set()
    for x in d["deals"]:
        if x["id"] in RECHECK:
            note, cond = RECHECK[x["id"]]
            x["sourceNote"] = x["sourceNote"] + " · " + CHECKED + " 재확인(" + note + ")"
            x["checked"] = CHECKED
            if cond:
                x["condition"] = cond
            seen.add(x["id"])
    missing = set(RECHECK) - seen
    if missing:
        raise SystemExit("deals에서 찾지 못한 id: %s" % sorted(missing))

    before = len(d["lives"])
    have = {l["id"] for l in d["lives"]}
    added = []
    for l in NEW_LIVES:
        if l["id"] in have:
            continue
        d["lives"].append(l)
        added.append(l)
    d["lives"].sort(key=lambda l: (l["date"], l["time"], l["platform"]))
    d["updatedAt"] = "2026-12-11T22:12:00+09:00"

    with open("deals.json", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))

    print("확인 %d건 · 라이브 %d → %d (보충 %d)" % (len(seen), before, len(d["lives"]), len(added)))
    for l in added:
        print("  added:", l["date"], l["time"], l["platform"], l["title"])


if __name__ == "__main__":
    main()
