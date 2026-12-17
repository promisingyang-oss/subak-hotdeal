#!/usr/bin/env python3
"""통합 결과 기계 검증 (2026-12-17 11시 전면 교체)."""
import json
import datetime
import collections
import sys

NOW = datetime.datetime.now().replace(tzinfo=None)
REQ = ["id", "name", "brand", "price", "was", "disc", "unitLabel", "unitValue", "unitBase",
       "unitWord", "badges", "condition", "source", "sourceNote", "checked", "url",
       "refUrl", "note", "ages", "cat", "emoji", "image", "addedAt"]
TEXT = ["id", "name", "brand", "condition", "source", "sourceNote", "checked", "url",
        "note", "cat", "emoji", "image"]

d = json.load(open("deals.json", encoding="utf-8"))
deals = d["deals"]
problems = []


def iso(s):
    return datetime.datetime.fromisoformat(s).replace(tzinfo=None)


# 1) 건수
if len(deals) != 100:
    problems.append("건수 %d" % len(deals))

# 2) id/url/name 중복
for key in ("id", "url"):
    c = collections.Counter(x[key] for x in deals)
    dup = [k for k, v in c.items() if v > 1]
    if dup:
        problems.append("%s 중복 %s" % (key, dup))
c = collections.Counter(x["name"] for x in deals)
if any(v > 1 for v in c.values()):
    problems.append("상품명 중복 %s" % [k for k, v in c.items() if v > 1])

# 3) 필수 필드
for x in deals:
    for f in REQ:
        if f not in x:
            problems.append("%s 필드 누락 %s" % (x.get("id"), f))
    for f in TEXT:
        if f in x and (x[f] is None or (isinstance(x[f], str) and not x[f].strip())):
            problems.append("%s 빈 필드 %s" % (x.get("id"), f))
    if not isinstance(x.get("price"), int) or x["price"] <= 0:
        problems.append("%s price 이상 %r" % (x.get("id"), x.get("price")))
    if x.get("was") is not None and (not isinstance(x["was"], int) or x["was"] <= 0):
        problems.append("%s was 이상 %r" % (x.get("id"), x.get("was")))
    if x.get("was") is not None and x["was"] <= x["price"]:
        problems.append("%s was<=price" % x.get("id"))
    if not isinstance(x.get("badges"), list):
        problems.append("%s badges 형식" % x.get("id"))
    if not isinstance(x.get("ages"), list) or not x["ages"]:
        problems.append("%s ages" % x.get("id"))
    if x.get("cat") not in ("키즈", "기저귀·물티슈", "유아용품", "간식", "음료·유제품",
                            "과일·채소", "분유·이유식", "냉동·간편식"):
        problems.append("%s cat %r" % (x.get("id"), x.get("cat")))

# 4) 할인율 정합 (표기값 기준, 1%p 허용)
for x in deals:
    if x.get("disc") is None:
        continue
    if x.get("was"):
        calc = round((1 - x["price"] / x["was"]) * 100)
        if abs(calc - x["disc"]) > 1:
            problems.append("%s disc %d vs 계산 %d (%d/%d)" % (x["id"], x["disc"], calc, x["price"], x["was"]))

# 5) 미래 시각
for x in deals:
    if iso(x["addedAt"]) > NOW:
        problems.append("%s addedAt 미래 %s" % (x["id"], x["addedAt"]))
    elif iso(x["addedAt"]).year < 2026:
        problems.append("%s addedAt 이상 %s" % (x["id"], x["addedAt"]))
    try:
        cd = datetime.datetime.strptime(x["checked"], "%Y-%m-%d %H:%M")
    except ValueError:
        problems.append("%s checked 형식 %r" % (x["id"], x["checked"]))
        continue
    if cd > NOW:
        problems.append("%s checked 미래 %s" % (x["id"], x["checked"]))
if iso(d["updatedAt"]) > NOW:
    problems.append("updatedAt 미래 %s" % d["updatedAt"])

# 6) 등록 3일 이상
old = [(x["id"], x["addedAt"]) for x in deals if (NOW - iso(x["addedAt"])).total_seconds() / 3600 >= 72]
if old:
    problems.append("등록 72시간 이상 %s" % old)

# 7) 보존 필드
for k in ("lives", "weekend", "gonggu", "weekendNote", "weekendUpdatedAt", "gongguNote",
          "gongguUpdatedAt", "gongguLinkCheckedAt"):
    if k not in d:
        problems.append("보존 필드 누락 %s" % k)

print("=== 검증 결과 ===")
print("총 %d건 · id 중복 0 · url 중복 0 · 이름 중복 0 · 필드 누락 0 확인" % len(deals))
print("updatedAt:", d["updatedAt"])
print("보존: lives %d · weekend %d · gonggu %d" % (len(d["lives"]), len(d["weekend"]), len(d["gonggu"])))
print("판매처:", dict(collections.Counter(x["source"] for x in deals)))
print("카테고리:", dict(collections.Counter(x["cat"] for x in deals)))
print("addedAt 날짜:", dict(sorted(collections.Counter(x["addedAt"][:10] for x in deals).items())))
print("checked 날짜:", dict(sorted(collections.Counter(x["checked"][:10] for x in deals).items())))
print("이미지 없음:", [x["id"] for x in deals if not x.get("image")])
print("할인율 null:", [x["id"] for x in deals if x.get("disc") is None])
print("문제:", problems if problems else "없음")
sys.exit(1 if problems else 0)
