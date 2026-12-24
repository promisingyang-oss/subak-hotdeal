# -*- coding: utf-8 -*-
"""2026-12-25 07시 오늘공구 50건 수집 → subak-hotdeal/work/draft_gonggu.json"""
import json, os, re
from datetime import date

NOW = "2026-12-25T07:26:00+09:00"
CHECKED = "2026-12-25 07:26"
BASE = "https://www.09now.com/dp/{}"
GO = "https://www.09now.com/go/{}"
TODAY = date(2026, 12, 25)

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
 "쩝대장ㅣ라면레시피 간식추천 초간단레시피": ("jjeopdaejang", "모아드·맘캘린더에서 '쩝대장ㅣ라면레시피 간식추천 초간단레시피 = 인스타그램 @jjeopdaejang'을 확인했고, 이 계정의 최근 공구에 난각번호 1번 유정란(새벽햇살계란)이 포함돼 있으며 12/14 회차 오늘공구에서도 같은 계정으로 연결했던 진행자이며, 인스타그램 프로필(@jjeopdaejang)을 직접 열어 이름과 소개(우리별피자 공구 안내)가 일치하는 것을 확인했습니다."),
 "푸푸네 집 | 육아 • 정보 • 아기가있는집": ("poopu_zip", "공구픽·할인요정·공구잇에서 '푸푸네 집 = @poopu_zip'으로 표기되고 진행 중 공구가 '하뚱 세이하우스 + 자석놀이 2차 69,000원 12/27 마감'으로 이번 공구와 일치하며, 인포크링크(link.inpock.co.kr/poopu_zip)와 09now 상세 본문의 '@poopu_zip 팔로우' 문구도 계정을 확인해 줍니다. 인스타그램 프로필(@poopu_zip)을 직접 열어 프로필명 '푸푸네 집 | 육아 • 정보 • 아기가있는집'과 '하뚱 이벤트' 하이라이트를 확인했습니다."),
 "하이얀 | 삼남매 육아 •살림": ("iam.hayan", "할인요정·인스타통계에서 '하이얀 | 삼남매 육아•살림 = 인스타그램 @iam.hayan'으로 표기되고, 이 계정 소개글에 '소중한습관 피니셔 12/22~12/25'가 걸려 있어 이번 공구(12/22~12/25)와 일치합니다. 인포크링크(link.inpock.co.kr/hiyan)와 09now 상세 해시태그(#하이얀공구)도 일치합니다. 인스타그램 프로필(@iam.hayan)을 직접 열어 소개글의 '소중한습관 피니셔 3종, 물티슈 12/22~12/25' 문구를 확인했습니다."),
 "라미마켓🌈 슈슈엘르": ("rami_eun.j", "하이프오디언스·스레드에서 '라미마켓🌈 슈슈엘르 = @rami_eun.j(아동복 슈슈엘르 운영)'로 표기되고, 인포크링크(link.inpock.co.kr/ramimk)에 '레몬테라피 주방세제 4L×2+공병 15,900원'이 걸려 있어 이번 공구와 일치합니다. 12/14 회차 오늘공구에서도 같은 계정으로 연결했던 진행자이며, 인스타그램 프로필(@rami_eun.j)을 직접 열어 프로필명 '라미마켓🌈 슈슈엘르'와 인포크링크(link.inpock.co.kr/ramimk)를 확인했습니다."),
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
        "id": "gg-new-20261225-%d" % i,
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

note = ("2026-12-25 07시 기준 09now(지금하는공구) 인기순 목록 39건(39위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝남)과, "
        "그 목록과 겹치지 않는 식품 인기순 11건을 이어 붙인 50건입니다. 이미 마감된 공구(12/24 마감분)는 넣지 않았고 순서는 인기순 그대로입니다. "
        "제목·순서·마감 표시는 09now 인기순 목록 화면에서, 기간·가격·할인율·카테고리는 09now 상세 페이지 값과 대조해 확인했습니다. "
        "진행자 인스타그램 계정을 확인한 %d건은 인스타그램 프로필로 연결했습니다(계정 미확인 폴백 %d건). "
        "40~50번은 전체 인기순이 아니라 식품 인기순 순서입니다. "
        "이번 수집에서는 인스타그램 프로필 페이지가 비로그인으로 열려 신규 진행자 4곳(@jjeopdaejang·@poopu_zip·@iam.hayan·@rami_eun.j)의 계정을 프로필 화면에서 직접 확인했고, 게시물 직링크 대신 진행자 인스타그램 프로필로 연결했습니다. "
        "09now가 비로그인 화면에서 내려주는 인스타그램 아이디·링크는 변조값이어서 쓰지 않았습니다." % (n_profile, n_dp))

removed_ended = [o for o in removed if (o.get("endDate") or "") < "2026-12-25"]
removed_pushed = [o for o in removed if (o.get("endDate") or "") >= "2026-12-25"]

summary = {
    "baseDate": "2026-12-25",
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
    "text": ("2026-12-25 07시 오늘공구 50건(일반 인기순 39 + 식품 인기순 11. 일반 인기순 목록이 39위에서 끝나 식품에서 1건 더 채움). "
             "직전(12/24 07시) 대비 신규 %d건·제외 %d건(그중 12/24 마감 %d건: %s / 인기순 50건 밖 %d건: %s)·가격 변동 %d건·기간 변경 %d건. "
             "오늘(12/25) 마감 %d건, 오픈예정 %d건(%s). 링크 분포: 인스타그램 프로필 %d건·게시물 %d건·09now 폴백 %d건."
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
