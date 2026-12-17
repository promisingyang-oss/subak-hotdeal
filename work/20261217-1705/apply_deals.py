#!/usr/bin/env python3
"""2026-12-17 17시 회차: deals checked/sourceNote 갱신 · 출발 문구 정정 · lives 시작 지난 방송 제거."""
import json, datetime

KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
STAMP_OHOU = "2026-12-17 17:12"
STAMP_GM = "2026-12-17 17:12"
SHORT_OHOU = "12/17 17:12"
SHORT_GM = "12/17 17:12"

base = "/workspace/subak-hotdeal/work/20261217-1705/"
d = json.load(open(base + "deals.backup.json", encoding="utf-8")) if False else json.load(
    open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
by = {x["id"]: x for x in d["deals"]}
ver = {v["id"]: v for v in json.load(open(base + "verify25.json", encoding="utf-8"))}

OU = ["new-20261217-c7", "new-20261217-b7", "new-20261217-b8", "new-20261217-b9", "new-20261217-b10",
      "new-20261217-b11", "new-20261217-b12", "new-20261217-b13", "new-20261217-b14", "new-20261217-b15",
      "new-20261217-b16", "new-20261217-b17", "new-20261217-b18", "new-20261217-b19", "new-20261217-b20",
      "new-20261217-b21", "new-20261217-b22", "new-20261217-b23", "new-20261217-b24", "new-20261217-b25",
      "new-20261217-b26", "new-20261217-b28", "new-20261217-b30", "new-20261217-b31"]
GM = {"new-20261217-b29": (20400, 27900, 26)}

changed = []
for i in OU:
    x = by[i]
    v = ver[i]
    assert int(v["sellingPrice"]) == x["price"], (i, v["sellingPrice"], x["price"])
    assert int(v["regularPrice"]) == x["was"], (i, v["regularPrice"], x["was"])
    assert v["isSoldOut"] == "false" and v["isBuyable"] == "true", i
    line = "%s 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음) → 유지" % (
        SHORT_OHOU, format(x["price"], ","), format(x["was"], ","), x["disc"])
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP_OHOU
    changed.append(i)

for i, (p, w, pct) in GM.items():
    x = by[i]
    assert x["price"] == p and x["was"] == w and x["disc"] == pct, i
    line = "%s 재확인(브라우저 화면: 기존가 %s원·할인률 %d%%·판매가 %s원·구매하기 노출) → 유지" % (
        SHORT_GM, format(w, ","), pct, format(p, ","))
    x["sourceNote"] = (x["sourceNote"] + " · " + line) if x["sourceNote"] else line
    x["checked"] = STAMP_GM
    changed.append(i)

# ── 출발 문구 정정(가격과 무관, 페이지 표시가 '오늘출발 마감 → 내일 출발'로 바뀐 건) ──
dep_fix = {
    # 이번 순환 25건 중
    "new-20261217-b9": ("오늘출발(15:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b10": ("오늘출발(15:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b13": ("오늘출발(15:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b20": ("오늘출발(12:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b21": ("오늘출발(12:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b22": ("오늘출발(14:00까지)", "오늘출발 마감(내일 출발)"),
    # 순환 밖이지만 페이지를 확인한 오늘의집 17건
    "new-20261217-a13": ("15:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a14": ("14:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a15": ("14:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a16": ("14:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a25": ("14:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a28": ("14:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a30": ("12:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a31": ("15:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a33": ("12:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-a34": ("14:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261217-b32": ("오늘출발(12:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b33": ("오늘출발(12:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b41": ("오늘출발(12:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b42": ("오늘출발(12:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261217-b43": ("오늘출발(12:00까지)", "오늘출발 마감(내일 출발)"),
    "new-20261215-2": ("12:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
    "new-20261216-1": ("12:00까지 결제 시 오늘 출발", "오늘출발 마감(내일 출발)"),
}
cond_changed = []
for i, (old, new) in dep_fix.items():
    x = by[i]
    assert old in x["condition"], (i, x["condition"])
    x["condition"] = x["condition"].replace(old, new)
    note = " · 12/17 17:12 출발 문구 정정(페이지 '지금 주문시 내일 출발')"
    if note.strip() not in x["sourceNote"]:
        x["sourceNote"] = x["sourceNote"] + note
    cond_changed.append(i)

# G마켓 3건 — 브라우저 화면 확인(오늘출발 마감으로 내일출발 예정 · 12/19(토) 도착 예측)
gm_cond = {
    "new-20261217-a19": "25,700 → 6,720원(쿠폰가·73%) · 무료배송(한진) · 오늘출발 마감(내일 출발) · 12/19(토) 도착 90% · 상품평 2,702 · 구매 6만+",
    "new-20261217-a44": "41,000 → 34,850원(쿠폰가·15%) · 무료배송(CJ) · 오늘출발 마감(내일 출발) · 12/19(토) 도착 96%",
    "new-20261217-a45": "15,900 → 10,630원(쿠폰가·33%) · 무료배송(한진) · 오늘출발 마감(내일 출발) · 12/19(토) 도착 87% · 제주/도서 3,000원",
}
for i, c in gm_cond.items():
    by[i]["condition"] = c
    note = " · 12/17 17:12 출발 문구 정정(화면 '오늘출발 마감으로 내일출발 예정')"
    by[i]["sourceNote"] = by[i]["sourceNote"] + note
    cond_changed.append(i)

# ── lives: 시작 지난 방송 제거 ──
past_ids = []
keep = []
for l in d["lives"]:
    t = datetime.datetime.fromisoformat(l["date"] + "T" + l["time"] + ":00+09:00")
    if t <= NOW:
        past_ids.append((l["date"], l["time"], l["id"], l["title"]))
    else:
        keep.append(l)
d["lives"] = keep

oldest = min(d["deals"], key=lambda x: x["addedAt"])
age_h = (NOW - datetime.datetime.fromisoformat(oldest["addedAt"])).total_seconds() / 3600
print("oldest addedAt", oldest["addedAt"], oldest["id"], "age %.1fh" % age_h)
print("checked set:", len(changed), "unique", len(set(changed)))
print("condition changed:", len(cond_changed))
print("lives removed:", len(past_ids))
for p in past_ids:
    print("  ", p)
print("deals", len(d["deals"]), "→ lives", len(d["lives"]))
json.dump(d, open(base + "deals.new.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
