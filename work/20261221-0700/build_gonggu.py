# -*- coding: utf-8 -*-
"""2026-12-21 07시 오늘공구 50건 수집 → subak-hotdeal/work/draft_gonggu.json"""
import json, os, re
from datetime import date

NOW = "2026-12-21T07:20:00+09:00"
CHECKED = "2026-12-21 07:20"
BASE = "https://www.09now.com/dp/{}"
GO = "https://www.09now.com/go/{}"

HERE = os.path.dirname(os.path.abspath(__file__))
lists = json.load(open(os.path.join(HERE, "lists.json"), encoding="utf-8"))
details = json.load(open(os.path.join(HERE, "details.json"), encoding="utf-8"))
general, food = lists["general"], lists["food"]
gset = {r[1] for r in general}
selected = general + [r for r in food if r[1] not in gset][:11]
assert len(selected) == 50 and len({r[1] for r in selected}) == 50

prev = json.load(open(os.path.join(HERE, "..", "..", "deals.json"), encoding="utf-8"))
oldgg = prev.get("gonggu", [])
oldby = {x.get("code"): x for x in oldgg}

new_details = details["new_details"]
period_changes = details["shared_period_changes"]
host_overrides = details["host_overrides"]
FALLBACK = {"DXFD33Njaqj", "DXK5L8jEzUE"}

parent_map = {
 "유아동":"유아동","유아도서":"유아동","완구/교구":"유아동","베이비패션":"유아동","유아용품":"유아동","어린이건강":"유아동",
 "신발":"패션/잡화","패션/잡화":"패션/잡화",
 "식품":"식품","신선식품":"식품","가공식품":"식품","과자/간식":"식품",
 "뷰티/미용":"뷰티/미용","주방용품":"주방용품","주방가전":"주방용품","생활용품":"생활용품","생활잡화":"생활용품",
 "홈인테리어":"홈인테리어","인테리어잡화":"홈인테리어","건강":"건강","다이어트":"건강","어린이건강":"유아동",
 "해외숙소":"여행/티켓","여행/티켓":"여행/티켓",
}

def parse_dates(period):
    ms = re.findall(r'(\d{1,2})/(\d{1,2})', period)
    sm, sd = int(ms[0][0]), int(ms[0][1])
    em, ed = int(ms[1][0]), int(ms[1][1])
    start = date(2026, sm, sd)
    end_year = 2026 if em >= sm else 2027
    end = date(end_year, em, ed)
    return start.isoformat(), end.isoformat()

def status_and_deadline(label):
    lab = label.replace("!", "")
    if lab.startswith("오픈"):
        st = "오픈예정"
    elif lab.startswith("오늘마감") or lab.endswith("시간뒤 마감") or lab.endswith("분뒤 마감"):
        st = "오늘마감"
    else:
        st = "진행중"
    m = re.match(r'(마감|오픈) (\d+)일전', lab)
    if m:
        dd = ("D-" if m.group(1) == "마감" else "오픈 D-") + m.group(2)
    elif st == "오늘마감":
        dd = "D-DAY"
    elif st == "오픈예정":
        dd = "오픈 D-DAY"
    else:
        dd = ""
    dl = "오늘마감" if st == "오늘마감" else (lab if lab else "")
    return st, dd, dl

out = []
for i, (rank, code, label, title, hostName, price, orig, disc) in enumerate(selected, 1):
    o = oldby.get(code)
    if code in new_details:
        nd = new_details[code]
        cat, period, image = nd["cat"], nd["period"], nd["img"]
    else:
        assert o is not None, code
        cat = o.get("category")
        period = o.get("period")
        image = o.get("image")
        if code in period_changes:
            period = period_changes[code]["period"]
    sd, ed = parse_dates(period)
    st, dd, dl = status_and_deadline(label)
    if code in FALLBACK:
        ig = None
    elif code in host_overrides:
        ig = host_overrides[code]["host"].lstrip("@")
    else:
        assert o is not None, code
        ig = (o.get("host") or "").lstrip("@") or None
    if ig:
        url = "https://www.instagram.com/%s/" % ig
        linkType = "instagram_profile"
        if code in host_overrides:
            why = host_overrides[code]["why"]
        else:
            why = "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다."
        sttxt = {"오늘마감": "오늘 마감", "오픈예정": "오픈 예정", "진행중": "진행 중"}[st]
        note = "%s %s인 공구입니다. 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다. %s" % (period, sttxt, why)
        host = "@" + ig
    else:
        url = BASE.format(code)
        linkType = "09now_fallback"
        host = ""
        sttxt = {"오늘마감": "오늘 마감", "오픈예정": "오픈 예정", "진행중": "진행 중"}[st]
        note = "%s %s인 공구입니다. 진행자 인스타그램 계정을 확인하지 못해 09now 상세 페이지로 연결했습니다." % (period, sttxt)
    if disc:
        summary = "%s 공구, %d%% 할인 %s원(정가 %s원)" % (title, disc, format(price, ","), format(orig, ","))
    else:
        summary = "%s 공구, %s원" % (title, format(price, ","))
    out.append({
        "id": "gg-new-20261221-%d" % i,
        "title": title,
        "host": host,
        "hostName": hostName,
        "category": cat,
        "parentCategory": parent_map.get(cat, cat),
        "price": price,
        "priceText": format(price, ",") + "원",
        "originalPrice": orig,
        "discount": disc,
        "period": period,
        "status": st,
        "startDate": sd,
        "endDate": ed,
        "image": image,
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

# 직전(12/20 07시) 대비 비교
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

note = ("2026-12-21 07시 기준 09now(지금하는공구) 인기순 목록 39건(39위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝남)과, "
        "그 목록과 겹치지 않는 식품 인기순 11건을 이어 붙인 50건입니다. 이미 마감된 공구(12/20 마감분)는 넣지 않았고 순서는 인기순 그대로입니다. "
        "제목·순서·마감 표시는 09now 인기순 목록 화면에서, 기간·가격·할인율은 09now 상세 페이지 값과 대조해 확인했습니다. "
        "진행자 인스타그램 계정이 확인된 %d건은 인스타그램 프로필로, 계정을 확인하지 못한 %d건(%s)은 09now 상세 페이지로 연결했습니다. "
        "40~50번은 전체 인기순이 아니라 식품 인기순 순서입니다. "
        "인스타그램이 비로그인 접속을 로그인·오류로 막아 이번 수집에서도 공구 오픈 게시물(/p/, /reel/) 주소를 직접 확인하지 못했고, 계정이 확인된 진행자는 프로필로 연결했습니다. "
        "09now가 비로그인 화면에서 내려주는 인스타그램 링크는 변조값이어서 쓰지 않았습니다."
        % (n_profile, n_dp, ", ".join(x["title"][:20] for x in out if x["linkType"] == "09now_fallback")))

removed_ended = [o for o in removed if (o.get("endDate") or "") < "2026-12-21"]
removed_pushed = [o for o in removed if (o.get("endDate") or "") >= "2026-12-21"]

summary = {
    "baseDate": "2026-12-21",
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
    "text": ("2026-12-21 07시 오늘공구 50건(일반 인기순 39 + 식품 인기순 11; 일반 인기순은 39위에서 앱 안내로 끝남). "
             "직전(12/20 07시) 대비 신규 %d건·제외 %d건(그중 12/20 마감 %d건: %s / 인기순 50건 밖 %d건: %s)·가격 변동 %d건·기간 연장 %d건. "
             "오늘(12/21) 마감 %d건, 오픈예정 %d건(%s). 링크 분포: 인스타그램 프로필 %d건·게시물 %d건·09now 폴백 %d건."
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
    },
}
payload["gongguDiff"]["summary"] = summary["text"]

path_out = os.path.join(HERE, "..", "draft_gonggu.json")
with open(path_out, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=1)
print("wrote", os.path.abspath(path_out), "items:", len(out), "profile:", n_profile, "post:", n_post, "dp:", n_dp)
print("신규", len(added), "제외", len(removed), "기간변경", len(extended), "가격변경", len(changed_price), "오늘마감", len(today_closing), "오픈예정", len(opening_soon))
print("추가:", [x["title"] for x in added])
print("제외:", [(o["title"], o.get("endDate")) for o in removed])
print("기간/가격변경:", extended, changed_price)
print("오늘마감:", today_closing)
print("오픈예정:", opening_soon)
print("상태분포:", {s: sum(1 for x in out if x["status"] == s) for s in ["진행중", "오늘마감", "오픈예정"]})
print("링크분포:", {t: sum(1 for x in out if x["linkType"] == t) for t in ["instagram_profile", "instagram_post", "09now_fallback"]})
