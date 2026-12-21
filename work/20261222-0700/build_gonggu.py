# -*- coding: utf-8 -*-
"""2026-12-22 07시 오늘공구 50건 수집 → subak-hotdeal/work/draft_gonggu.json"""
import json, os, re
from datetime import date

NOW = "2026-12-22T07:15:00+09:00"
CHECKED = "2026-12-22 07:15"
BASE = "https://www.09now.com/dp/{}"
GO = "https://www.09now.com/go/{}"
TODAY = date(2026, 12, 22)

HERE = os.path.dirname(os.path.abspath(__file__))
lists = json.load(open(os.path.join(HERE, "lists.json"), encoding="utf-8"))
posters = json.load(open(os.path.join(HERE, "posters.json"), encoding="utf-8"))
general, food = lists["general"], lists["food"]
assert len(general) == 40
gset = {r[1] for r in general}
selected = general + [r for r in food if r[1] not in gset][:10]
assert len(selected) == 50 and len({r[1] for r in selected}) == 50

prev = json.load(open(os.path.join(HERE, "..", "..", "deals.json"), encoding="utf-8"))
oldgg = prev.get("gonggu", [])
oldby = {x.get("code"): x for x in oldgg}

# 신규 17건: 진행자 인스타그램 계정 확인 결과 (모두 프로필 확인, 폴백 없음)
NEW_HOSTS = {
 "럭키지후🍀 육아템•살림템•공구맛집": ("lucky__jihoo", "진행자명 '럭키지후'와 같은 이름의 인스타그램 계정(@lucky__jihoo)이며, 맘캘린더에서 12/22~12/26 '어린이집 준비물 모음전' 공구를 진행 중인 것으로 확인했습니다."),
 "리로네 | 취향을 담아 좋은 것만 소개해요": ("riro_mom", "진행자명 '리로네'와 같은 이름의 인스타그램 계정(@riro_mom)이며, 맘캘린더·인포크링크에서 12/21~12/24 '푸름이까꿍 그림책' 공구를 진행 중인 것으로 확인했습니다."),
 "범이원이": ("jw_son_diary", "진행자명 '범이원이'와 같은 이름의 인스타그램 계정(@jw_son_diary)이며, 맘캘린더에서 12/21~12/24 '클라 마스크' 공구를 진행 중인 것으로 확인했습니다."),
 "푸푸네 집 | 육아 • 정보 • 아기가있는집": ("poopu_zip", "진행자명 '푸푸네 집'과 같은 이름의 인스타그램 계정(@poopu_zip)이며, 공구픽·인포크링크에서 12/23 마감 '블루래빗 골라담기' 11,250원 공구를 진행 중인 것으로 확인했습니다."),
 "미니홈 | 살림꿀템•신혼일상•집밥": ("mini_home_____", "진행자명 '미니홈'과 같은 이름의 인스타그램 계정(@mini_home_____)이며, 82마켓·인공에서 12/23 마감 대형 러그 공구를 진행 중인 것으로 확인했습니다."),
 "호들뭉치의 식단기록": ("hodeul_mungchi", "진행자명 '호들뭉치의 식단기록'과 같은 이름의 인스타그램 계정(@hodeul_mungchi)이며, 맘캘린더에서 12/21~12/24 '21일 비쎌 스팀 청소기' 공구를 진행 중인 것으로 확인했습니다."),
 "따홍맘 | 우당탕탕 현실 육아🐥": ("with_ddahong", "진행자명 '따홍맘'과 같은 이름의 인스타그램 계정(@with_ddahong)이며, 위시버니에서 12/21~12/23 '생선찜, 생선큐브, 다짐육' 57,000원→27,800원(51%) 공구를 진행 중인 것으로 확인했습니다."),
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
        # 오늘 오픈하는 공구 (오전 10시 등 시간 지정)
        if "오픈" in lab or re.search(r'(오전|오후|\d+시)', period.split('~')[0]):
            return "오픈예정", "오픈 D-DAY", "오늘 오픈"
        return "진행중", "D-DAY", lab
    days = (end - TODAY).days
    assert lab == "마감 %d일전" % days, (lab, days, period)
    return "진행중", "D-%d" % days, lab

def img_for(code):
    path = posters[code]
    return "https://hit.09now.com/instagram/%s/%s_high.webp" % (code, path)

# 이전 회차에서 확인한 진행자 계정을 hostName으로 이어받기 위한 표
old_host_by_name = {}
for x in oldgg:
    if x.get("hostName") and x.get("host"):
        old_host_by_name.setdefault(x["hostName"], x["host"])
# 과거 회차(12/15)에서 확인해 둔 진행자 계정
old_host_by_name.setdefault("셔니맘공구 | 육아•리빙 최저가공구", "@tozzi.strong")

out = []
new_details = {}
period_changes = {}
host_new = {}

for i, (rank, code, label, title, hostName, nums, disc, period, cat) in enumerate(selected, 1):
    o = oldby.get(code)
    if o is None:
        new_details[code] = {"cat": cat, "period": period, "img": img_for(code)}
    else:
        cat = o.get("category")
        if o.get("period") != period:
            period_changes[code] = {"period": period, "from": o.get("period")}
    price = nums[-1]
    orig = nums[0] if len(nums) > 1 else None
    if o is not None:
        # 카드 값과 이전 회차 값 대조 (가격 변동 없는지 확인)
        if price != o.get("price"):
            raise AssertionError((code, "price changed", o.get("price"), price))
        assert orig == o.get("originalPrice"), (code, orig, o.get("originalPrice"))
        assert disc == o.get("discount"), (code, disc, o.get("discount"))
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
        "id": "gg-new-20261222-%d" % i,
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
        "image": img_for(code) if o is None else o["image"],
        "buyUrl": GO.format(code),
        "refUrl": BASE.format(code),
        "linkType": linkType,
        "url": url,
        "checked": CHECKED,
        "rank": i,
        "code": code,
        "sourceRank": "인기순" if i <= 40 else "식품 인기순",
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

note = ("2026-12-22 07시 기준 09now(지금하는공구) 인기순 목록 40건(40위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝남)과, "
        "그 목록과 겹치지 않는 식품 인기순 10건을 이어 붙인 50건입니다. 이미 마감된 공구(12/21 마감분)는 넣지 않았고 순서는 인기순 그대로입니다. "
        "제목·순서·마감 표시는 09now 인기순 목록 화면에서, 기간·가격·할인율·카테고리는 09now 상세 페이지 값과 대조해 확인했습니다. "
        "진행자 인스타그램 계정을 확인한 %d건은 인스타그램 프로필로 연결했습니다(계정 미확인 폴백 %d건). "
        "41~50번은 전체 인기순이 아니라 식품 인기순 순서입니다. "
        "인스타그램이 비로그인 접속을 로그인으로 막아 이번 수집에서도 공구 오픈 게시물(/p/, /reel/) 주소를 직접 확인하지 못했고, 계정이 확인된 진행자는 프로필로 연결했습니다. "
        "09now가 비로그인 화면에서 내려주는 인스타그램 아이디·링크는 변조값이어서 쓰지 않았습니다." % (n_profile, n_dp))

removed_ended = [o for o in removed if (o.get("endDate") or "") < "2026-12-22"]
removed_pushed = [o for o in removed if (o.get("endDate") or "") >= "2026-12-22"]

summary = {
    "baseDate": "2026-12-22",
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
    "text": ("2026-12-22 07시 오늘공구 50건(일반 인기순 40 + 식품 인기순 10). "
             "직전(12/21 07시) 대비 신규 %d건·제외 %d건(그중 12/21 마감 %d건: %s / 인기순 50건 밖 %d건: %s)·가격 변동 %d건·기간 변경 %d건. "
             "오늘(12/22) 마감 %d건, 오픈예정 %d건(%s). 링크 분포: 인스타그램 프로필 %d건·게시물 %d건·09now 폴백 %d건."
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

json.dump({"new_details": new_details, "period_changes": period_changes, "host_new": host_new},
          open(os.path.join(HERE, "details.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

path_out = os.path.join(HERE, "..", "draft_gonggu.json")
with open(path_out, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=1)
print("wrote", os.path.abspath(path_out), "items:", len(out), "profile:", n_profile, "post:", n_post, "dp:", n_dp)
print("신규", len(added), "제외", len(removed), "기간변경", len(extended), "가격변경", len(changed_price), "오늘마감", len(today_closing), "오픈예정", len(opening_soon))
print("추가:", [x["title"] for x in added])
print("제외:", [(o["title"], o.get("endDate")) for o in removed])
print("기간변경:", [(e["title"][:20], e["periodFrom"], e["periodTo"]) for e in extended])
print("오늘마감:", today_closing)
print("오픈예정:", opening_soon)
print("상태분포:", summary["statusDistribution"])
print("링크분포:", summary["linkDistribution"])
