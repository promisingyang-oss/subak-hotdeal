# -*- coding: utf-8 -*-
"""2026-12-24 07시 오늘공구 50건 수집 → subak-hotdeal/work/draft_gonggu.json"""
import json, os, re
from datetime import date

NOW = "2026-12-24T07:30:00+09:00"
CHECKED = "2026-12-24 07:30"
BASE = "https://www.09now.com/dp/{}"
GO = "https://www.09now.com/go/{}"
TODAY = date(2026, 12, 24)

HERE = os.path.dirname(os.path.abspath(__file__))
lists = json.load(open(os.path.join(HERE, "lists.json"), encoding="utf-8"))
posters = json.load(open(os.path.join(HERE, "posters.json"), encoding="utf-8"))
general, food = lists["general"], lists["food"]
assert len(general) == 39
gset = {r["code"] for r in general}
selected = general + [r for r in food if r["code"] not in gset][:11]
assert len(selected) == 50 and len({r["code"] for r in selected}) == 50

prev = json.load(open(os.path.join(HERE, "..", "..", "deals.json"), encoding="utf-8"))
oldgg = prev.get("gonggu", [])
oldby = {x.get("code"): x for x in oldgg}

# 오늘 새로 확인·이어받은 진행자 인스타그램 계정 (모두 프로필 확인, 폴백 없음)
NEW_HOSTS = {
 "무끼 | 육아·먹거리·자기관리": ("mukizm", "이전 회차(12/18) 오늘공구에서 같은 진행자명(무끼 | 육아·먹거리·자기관리)으로 확인한 계정(@mukizm)을 그대로 이어받았습니다."),
 "가을이네𝜗ৎ": ("mybabyautumn_", "진행자명 '가을이네𝜗ৎ'과 인스타그램 프로필(@mybabyautumn_, 소개 '가을이와 함께 크는 육아기록')이 일치하며, 이 계정의 i100 과일자르기 공구 게시물(12/22~12/27)과 날짜·상품이 맞는 것을 확인했습니다."),
 "셔니┃육아 꿀팁•육아템 소개": ("im.cyeon", "맘캘린더의 주니 공구 목록에서 '주니 안전가드 셔니(2026-12-23~2026-12-27)' 카드가 인스타그램 @im.cyeon으로 연결되는 것을 확인했고, 상품(주니 필수안전템 4종)·기간이 일치합니다."),
 "크니키즈": ("knikni_kids", "인스타그램·스레드 계정 @knikni_kids(육아·이유식 계정)가 같은 이름('크니키즈')으로 활동 중이고, 09now 커뮤니티 최근글에도 knikni_kids가 올린 글이 보이며, 09now 상세에 표시된 변조 아이디(kngkni_kidj)와도 형태가 대응합니다."),
 "하담이네 | 엄마가 고른 육아·살림 PICK ꙳₊⁺⋆🪄": ("hadamzzang", "모아드·위시버니에서 '하담이네 | 엄마가 고른 육아·살림 PICK ꙳₊⁺⋆🪄' = 인스타그램 @hadamzzang으로 표기되고, 링크페이지(link.inpock.co.kr/hadamzzang)에 '하담이네x라라메드 엉덩이클렌저·헤어미스트'가 걸려 있어 12/22~12/26 라라메드 공구와 일치합니다."),
 "으노맘 | 데일리으노마켓": ("euno._.mommy", "이전 회차(12/18~12/19) 오늘공구에서 같은 진행자명(으노맘 | 데일리으노마켓)으로 확인한 계정(@euno._.mommy)을 그대로 이어받았습니다."),
 "하유네 ꔚ yumi Sim🍀": ("haune_always", "진행자 '하유네'는 이전 회차 오늘공구에서 같은 이름으로 확인한 계정(@haune_always)을 그대로 이어받았습니다(표시 이름의 특수문자만 달라짐)."),
}

parent_map = {
 "유아동":"유아동","유아도서":"유아동","완구/교구":"유아동","베이비패션":"유아동","유아용품":"유아동","어린이건강":"유아동",
 "신발":"패션/잡화","패션/잡화":"패션/잡화",
 "식품":"식품","신선식품":"식품","가공식품":"식품","과자/간식":"식품",
 "뷰티/미용":"뷰티/미용","주방용품":"주방용품","주방가전":"주방용품","생활용품":"생활용품","생활잡화":"생활용품",
 "홈인테리어":"홈인테리어","인테리어잡화":"홈인테리어","패브릭":"홈인테리어",
 "생활가전":"가전/디지털","가전/디지털":"가전/디지털",
 "건강":"건강","다이어트":"건강","해외숙소":"여행/티켓","여행/티켓":"여행/티켓",
}

def parse_dates(period):
    ms = re.findall(r'(\d{1,2})/(\d{1,2})', period)
    sm, sd = int(ms[0][0]), int(ms[0][1])
    em, ed = int(ms[1][0]), int(ms[1][1])
    sy = TODAY.year if sm >= TODAY.month else TODAY.year + 1
    start = date(sy, sm, sd)
    ey = sy if (em, ed) >= (sm, sd) else sy + 1
    end = date(ey, em, ed)
    return start, end

def status_of(start, end, label, period):
    lab = label.replace("!", "").strip()
    if end == TODAY:
        return "오늘마감", "D-DAY", "오늘마감"
    if start > TODAY:
        days = (start - TODAY).days
        assert lab == "오픈 %d일전" % days, (lab, days, period)
        return "오픈예정", "오픈 D-%d" % days, lab
    if start == TODAY:
        if "오픈" in lab or re.search(r'(오전|오후|\d+시)', period.split('~')[0]):
            return "오픈예정", "오픈 D-DAY", "오늘 오픈"
        return "진행중", "D-DAY", lab
    days = (end - TODAY).days
    assert lab == "마감 %d일전" % days, (lab, days, period)
    return "진행중", "D-%d" % days, lab

def img_for(code):
    path = posters[code]
    return "https://hit.09now.com/instagram/%s/%s_high.webp" % (code, path)

old_host_by_name = {}
for x in oldgg:
    if x.get("hostName") and x.get("host"):
        old_host_by_name.setdefault(x["hostName"], x["host"])
old_host_by_name.setdefault("셔니맘공구 | 육아•리빙 최저가공구", "@tozzi.strong")

out = []
new_details = {}
period_changes = {}
host_new = {}
image_updates = {}

for i, r in enumerate(selected, 1):
    code = r["code"]
    label, period, cat, title, hostName = r["label"], r["period"], r["cat"], r["title"], r["host"]
    nums, disc = r["nums"], r["disc"]
    o = oldby.get(code)
    if o is None:
        new_details[code] = {"cat": cat, "period": period, "img": img_for(code),
                             "price": nums[-1], "orig": nums[0] if len(nums) > 1 else None, "disc": disc}
    else:
        cat = o.get("category")
        if o.get("period") != period:
            period_changes[code] = {"period": period, "from": o.get("period")}
    price = nums[-1]
    orig = nums[0] if len(nums) > 1 else None
    if o is not None:
        if price != o.get("price"):
            raise AssertionError((code, "price changed", o.get("price"), price))
        assert orig == o.get("originalPrice"), (code, orig, o.get("originalPrice"))
        assert disc == o.get("discount"), (code, disc, o.get("discount"))
        if img_for(code) != o.get("image"):
            image_updates[code] = {"from": o.get("image"), "to": img_for(code)}
    sd, ed = parse_dates(period)
    st, dd, dl = status_of(sd, ed, label, period)
    if o is not None and o.get("host"):
        ig = o["host"].lstrip("@")
        why = "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다."
    elif hostName in NEW_HOSTS:
        ig, why = NEW_HOSTS[hostName]
        host_new[code] = {"host": "@" + ig, "why": why}
    elif hostName in old_host_by_name:
        ig = old_host_by_name[hostName].lstrip("@")
        why = "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다."
        host_new[code] = {"host": "@" + ig, "why": why}
    else:
        raise AssertionError("unknown host: " + hostName)
    url = "https://www.instagram.com/%s/" % ig
    linkType = "instagram_profile"
    sttxt = {"오늘마감": "오늘 마감", "오픈예정": "오픈 예정", "진행중": "진행 중"}[st]
    note = "%s %s인 공구입니다. 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다. %s" % (period, sttxt, why)
    if disc:
        summary = "%s 공구, %d%% 할인 %s원(정가 %s원)" % (title, disc, format(price, ","), format(orig, ","))
    else:
        summary = "%s 공구, %s원" % (title, format(price, ","))
    out.append({
        "id": "gg-new-20261224-%d" % i,
        "title": title,
        "host": "@" + ig,
        "hostName": hostName,
        "category": cat,
        "parentCategory": parent_map.get(cat, cat),
        "price": price,
        "priceText": format(price, ",") + "원",
        "originalPrice": orig,
        "discount": disc,
        "period": period,
        "status": st,
        "startDate": sd.isoformat(),
        "endDate": ed.isoformat(),
        "image": img_for(code),
        "buyUrl": GO.format(code),
        "refUrl": BASE.format(code),
        "linkType": linkType,
        "url": url,
        "checked": CHECKED,
        "rank": i,
        "code": code,
        "sourceRank": "인기순" if i <= 39 else "식품 인기순",
        "deadline": dl,
        "dDay": dd,
        "summary": summary,
        "note": note,
    })

newcodes = {x["code"] for x in out}
added = [x for x in out if x["code"] not in oldby]
removed = [o for o in oldgg if o.get("code") not in newcodes]
extended = []
changed_price = []
for x in out:
    o = oldby.get(x["code"])
    if o:
        if o.get("endDate") != x["endDate"] or o.get("period") != x["period"]:
            extended.append({"title": x["title"], "code": x["code"], "from": o.get("endDate"), "to": x["endDate"],
                             "periodFrom": o.get("period"), "periodTo": x.get("period"),
                             "priceFrom": o.get("price"), "priceTo": x["price"]})
        if o.get("price") != x["price"]:
            changed_price.append({"title": x["title"], "code": x["code"], "from": o.get("price"), "to": x["price"]})

n_profile = sum(1 for x in out if x["linkType"] == "instagram_profile")
n_post = sum(1 for x in out if x["linkType"] == "instagram_post")
n_dp = sum(1 for x in out if x["linkType"] not in ("instagram_profile", "instagram_post"))
today_closing = [x["title"] for x in out if x["status"] == "오늘마감"]
opening_soon = [x["title"] for x in out if x["status"] == "오픈예정"]

note = ("2026-12-24 07시 기준 09now(지금하는공구) 인기순 목록 39건(39위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝남)과, "
        "그 목록과 겹치지 않는 식품 인기순 11건을 이어 붙인 50건입니다. 이미 마감된 공구(12/23 마감분)는 넣지 않았고 순서는 인기순 그대로입니다. "
        "제목·순서·마감 표시는 09now 인기순 목록 화면에서, 기간·가격·할인율·카테고리는 09now 상세 페이지 값과 대조해 확인했습니다. "
        "진행자 인스타그램 계정을 확인한 %d건은 인스타그램 프로필로 연결했습니다(계정 미확인 폴백 %d건). "
        "40~50번은 전체 인기순이 아니라 식품 인기순 순서입니다. "
        "인스타그램이 비로그인 접속을 로그인으로 막아 이번 수집에서도 공구 오픈 게시물(/p/, /reel/) 주소를 직접 확인하지 못했고, 계정이 확인된 진행자는 프로필로 연결했습니다. "
        "09now가 비로그인 화면에서 내려주는 인스타그램 아이디·링크는 변조값이어서 쓰지 않았습니다." % (n_profile, n_dp))

removed_ended = [o for o in removed if (o.get("endDate") or "") < "2026-12-24"]
removed_pushed = [o for o in removed if (o.get("endDate") or "") >= "2026-12-24"]

summary = {
    "baseDate": "2026-12-24",
    "total": len(out),
    "newCount": len(added),
    "newTitles": [x["title"] for x in added],
    "removedCount": len(removed),
    "removedTitles": [o["title"] for o in removed],
    "removedEndedCount": len(removed_ended),
    "removedEndedTitles": [o["title"] for o in removed_ended],
    "removedOutOfTop50Count": len(removed_pushed),
    "removedOutOfTop50Titles": [o["title"] for o in removed_pushed],
    "todayClosingCount": len(today_closing),
    "todayClosingTitles": today_closing,
    "openingSoonCount": len(opening_soon),
    "openingSoonTitles": opening_soon,
    "priceChangedCount": len(changed_price),
    "priceChanged": changed_price,
    "extendedCount": len(extended),
    "extended": extended,
    "linkDistribution": {"instagram_profile": n_profile, "instagram_post": n_post, "09now_fallback": n_dp},
    "statusDistribution": {"진행중": sum(1 for x in out if x["status"] == "진행중"), "오늘마감": len(today_closing), "오픈예정": len(opening_soon)},
    "text": ("2026-12-24 07시 오늘공구 50건(일반 인기순 39 + 식품 인기순 11. 일반 인기순 목록이 39위에서 끝나 식품에서 1건 더 채움). "
             "직전(12/23 07시) 대비 신규 %d건·제외 %d건(그중 12/23 마감 %d건: %s / 인기순 50건 밖 %d건: %s)·가격 변동 %d건·기간 변경 %d건. "
             "오늘(12/24) 마감 %d건, 오픈예정 %d건(%s). 링크 분포: 인스타그램 프로필 %d건·게시물 %d건·09now 폴백 %d건."
             % (len(added), len(removed), len(removed_ended), ", ".join(o["title"][:20] for o in removed_ended),
                len(removed_pushed), ", ".join(o["title"][:20] for o in removed_pushed),
                len(changed_price), len(extended), len(today_closing), len(opening_soon),
                ", ".join(opening_soon), n_profile, n_post, n_dp)),
}

payload = {
    "gongguUpdatedAt": NOW,
    "gongguLinkCheckedAt": NOW,
    "gongguNote": note,
    "gonggu": out,
    "summary": summary,
    "gongguDiff": {
        "newCount": len(added),
        "removedCount": len(removed),
        "extendedCount": len(extended),
        "newTitles": [x["title"] for x in added],
        "removedTitles": [o["title"] for o in removed],
        "extended": extended,
        "priceChanged": changed_price,
        "todayClosingCount": len(today_closing),
        "todayClosingTitles": today_closing,
        "openingSoonCount": len(opening_soon),
        "openingSoonTitles": opening_soon,
        "summary": summary["text"],
    },
}

json.dump({"new_details": new_details, "period_changes": period_changes, "host_new": host_new, "image_updates": image_updates},
          open(os.path.join(HERE, "details.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

path_out = os.path.join(HERE, "..", "draft_gonggu.json")
with open(path_out, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=1)
print("wrote", os.path.abspath(path_out), "items:", len(out), "profile:", n_profile, "post:", n_post, "dp:", n_dp)
print("신규", len(added), "제외", len(removed), "기간변경", len(extended), "가격변경", len(changed_price), "오늘마감", len(today_closing), "오픈예정", len(opening_soon))
print("추가:", [x["title"] for x in added])
print("제외:", [(o["title"], o.get("endDate")) for o in removed])
print("기간변경:", [(e["title"][:20], e["periodFrom"], e["periodTo"]) for e in extended])
print("이미지변경:", list(image_updates.keys()))
print("오늘마감:", today_closing)
print("오픈예정:", opening_soon)
print("상태분포:", summary["statusDistribution"])
print("링크분포:", summary["linkDistribution"])
print("호스트수정:", list(host_new.keys()))
