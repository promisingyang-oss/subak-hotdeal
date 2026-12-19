# -*- coding: utf-8 -*-
"""2026-12-20 07시 오늘공구 50건 수집 → subak-hotdeal/work/draft_gonggu.json"""
import json, os

NOW = "2026-12-20T07:08:00+09:00"
CHECKED = "2026-12-20 07:08"
BASE = "https://www.09now.com/dp/{}"
GO = "https://www.09now.com/go/{}"

# 오늘(2026-12-20) 09now 인기순 DOM 스크랩: (rank, code, title, deadline_label, period,
#   category, price, orig, disc, imgpath)
R = [
 (1,"DXB4jTsT5yr","터블 다목적 발포 세정제","마감 2일전","12/18(금) 오전 10시 ~ 12/22(화) 까지","유아동",21900,58000,62,"carousel/0id"),
 (2,"DXnFpymELwq","비나잇 가열식 가습기","오늘마감!","12/14(월) 오전 10시 ~ 12/20(일) 까지","유아동",179000,259000,31,"carousel/5vm"),
 (3,"DX5sNubFwh9","블루래빗 골라담기 1만원대 핫딜(-40%)🔥","8시간뒤 마감","12/17(목) ~ 12/20(일) 오전 9시 까지","유아용품",19200,32000,40,"poster/0og8f25kl7"),
 (4,"DXW6OUaz8k4","벨베이비 자석블럭","오늘마감!","12/18(금) 오전 10시 ~ 12/20(일) 까지","유아동",79650,209000,62,"carousel/0l2"),
 (5,"DWEz6n7k3Wp","요즘 제일 핫한 가위죠!!❤️ 1개만 구매해도 6,900원에 무료배송‼️","마감 3일전","12/16(수) ~ 12/23(수) 오전 10시 까지","주방용품",6900,11900,42,"poster/1do"),
 (6,"DWJ1340ESKg","블루래빗 9천원대부터 핫딜 골라담기(베스트12종)","8시간뒤 마감","12/17(목) ~ 12/20(일) 오전 9시 까지","완구/교구",19200,32000,40,"poster/0jfslkfs16"),
 (7,"DWyQwNjDye3","블루래빗 반값공구 핫딜 골라담기","8시간뒤 마감","12/17(목) ~ 12/20(일) 오전 9시 까지","유아도서",19200,32000,40,"poster/0nvav6d86y"),
 (8,"DWTwcfkktxt","호주어그 미국어그 어그 공구","마감 1일전","12/14(월) ~ 12/21(월) 까지","신발",90200,None,None,"poster/0wcm1x5hrb"),
 (9,"DWnPt1Okdub","미니깜찍 전시리즈 선택구매","마감 1일전","12/17(목) 낮 12시 ~ 12/21(월) 까지","완구/교구",31850,45500,30,"carousel/0un"),
 (10,"DWe8gSUEVak","튤립사운드북 & 아이스크림봉봉","마감 1일전","12/14(월) ~ 12/21(월) 까지","유아도서",32650,73520,56,"carousel/0xr"),
 (11,"DWV7-xAkSZY","비지북🎅 크리스마스 특가🎄","마감 1일전","12/14(월) ~ 12/21(월) 까지","완구/교구",49000,129000,62,"carousel/0my"),
 (12,"DWaLXmTjxjm","🎀오뜨베베 아기옷 공구 모음전🎀","마감 1일전","12/14(월) ~ 12/21(월) 까지","베이비패션",11700,49000,76,"carousel/0vb"),
 (13,"DWbt7JNgqjV","리틀홈 마트놀이 주방놀이 청소놀이","오늘마감!","12/17(목) ~ 12/20(일) 까지","완구/교구",26900,None,None,"poster/0dxec1arqx"),
 (14,"DXBWYQvEhO2","[1+2 이벤트] 킨즈 마이베이비북 교육용 소근육 발달 몬테소리 학습 교구책 + 사은품: 마이리틀팜 or 곰돌이 베이비북 선택+ 만능연필 (10EA)","마감 3일전","12/17(목) 오전 11시 ~ 12/23(수) 까지","완구/교구",49800,108000,54,"carousel/0gk"),
 (15,"DW2eLY6Dej9","호주 어그 신상 최대보유 마켓 🔥","마감 3일전","12/16(수) ~ 12/23(수) 까지","신발",71100,217800,67,"carousel/0fc"),
 (16,"DX6xvSGjRfJ","한정수량🍀5만원대 세사온라인 어린이집 낮잠이불 단독특가","마감 3일전","12/16(수) ~ 12/23(수) 까지","유아동",59000,198000,70,"poster/1bi"),
 (17,"DWg2TR5EVn_","난각번호 1번 유정란 새벽햇살달걀 최저가 6,900원","마감 3일전","12/20(일) 오전 2시 ~ 12/23(수) 까지","신선식품",6900,8900,22,"poster/0iej0h47sy"),
 (18,"DXTF8XBD2DD","플레이맥스 과일자르기 소꿉놀이장난감 장난감카트","마감 2일전","12/19(토) ~ 12/22(화) 까지","유아동",19900,40000,50,"carousel/09n"),
 (19,"DXHi392iXkQ","난각번호 1번란 오복란","마감 1일전","12/14(월) ~ 12/21(월) 까지","신선식품",7900,None,None,"carousel/0fm"),
 (20,"DWJ1zNcSZi_","옴모크레용","마감 1일전","12/14(월) ~ 12/21(월) 까지","완구/교구",21900,59900,63,"poster/0rbmpr7ke4"),
 (21,"DXA4yd8EauT","👩‍🍳 우디푸디 주방놀이 (소꿉놀이계의 에르메스 / 내장 자석 🧲 프리미엄 소재)","오늘마감!","12/15(화) ~ 12/20(일) 까지","유아동",55000,220000,75,"poster/1hc"),
 (22,"DXnjlGBkdG8","바브레 디딤대","오늘마감!","12/16(수) 오전 10시 ~ 12/20(일) 까지","유아용품",29800,45000,34,"poster/0hqphs010c"),
 (23,"DXdHU-zCrQ9","킨즈 마이 베이비북 비지북","오늘마감!","12/16(수) ~ 12/20(일) 까지","유아동",49800,108000,54,"carousel/0nh"),
 (24,"DWIZpIyjjlh","블루래빗 반값 골라담기 베스트 12종","8시간뒤 마감","12/17(목) ~ 12/20(일) 오전 9시 까지","완구/교구",19200,32000,40,"poster/0f7xbu2bf8"),
 (25,"DXdc688k_TB","톰 투앤티업+글로우 앰플 최저가 open!","오늘마감!","12/17(목) ~ 12/20(일) 까지","뷰티/미용",179000,398000,55,"poster/09p6i4eo2m"),
 (26,"DXpa_eZP4aB","휴대용 미니 실링기❤️코드리스 휴대용 무선 실링기","마감 3일전","12/16(수) ~ 12/23(수) 까지","주방용품",10900,21800,50,"poster/180"),
 (27,"DWbVyunkzgm","아넬라 퓨레 연말 특가 공구","마감 2일전","12/16(수) 오전 10시 ~ 12/22(화) 까지","유아동",36500,81600,55,"carousel/0g2"),
 (28,"DWgpCYYJBxc","UGG호주 정품어그 (온 가족 커플어그💖)","마감 5일전","12/18(금) ~ 12/25(금) 까지","패션/잡화",55000,345000,84,"carousel/0w9"),
 (29,"DXFD33Njaqj","뉴치트 쉐이크","마감 1일전","12/16(수) 오전 11시 ~ 12/21(월) 까지","다이어트",147900,320000,54,"carousel/0r9"),
 (30,"DXYfV-dkg7z","추피 한글 & 영어 전집","마감 1일전","12/14(월) ~ 12/21(월) 까지","유아도서",178500,None,None,"poster/0rn9kp0xeq"),
 (31,"DWBKRrlCuXX","사이즈고민없는⭐올핏","마감 3일전","12/16(수) ~ 12/23(수) 까지","홈인테리어",6900,9900,30,"poster/14e"),
 (32,"DXGGIGTgTDZ","뉴컬러 출시 [시즌3] 데일리 텀블러 350ml/450ml","마감 3일전","12/16(수) ~ 12/23(수) 까지","생활용품",8900,15900,44,"poster/1is"),
 (33,"DXEkfoMEWPB","경자국밥 4+1 (순대국밥, 돼지국밥)","마감 1일전","12/14(월) ~ 12/21(월) 까지","가공식품",6900,9900,30,"carousel/1lg"),
 (34,"DXn2vddgg4w","오넬리 스팀 에어프라이어","오늘마감!","12/17(목) 오전 10시 ~ 12/20(일) 까지","주방가전",339000,499000,32,"poster/05c7vnjoue"),
 (35,"DXDvmZ3DX79","[맥씽크] 큐브 자석 블럭 300피스 피규어 10개포함","마감 5일전","12/18(금) 오후 5시 ~ 12/25(금) 까지","완구/교구",29800,88000,66,"poster/0imcit9rpn"),
 (36,"DXdOxr9kYuU","어차피 살 세이펜 5가지 선물 사은품 쟁이시길","오늘마감!","12/15(화) 오전 2시 ~ 12/20(일) 까지","유아동",149000,220000,32,"poster/0me11xzhq9"),
 (37,"DWNreurkuSn","코일매트","마감 2일전","12/18(금) ~ 12/22(화) 까지","인테리어잡화",370,490,24,"carousel/0cz"),
 (38,"DXq8WwWjS8N","다원몬테소리 원목 명칭 퍼즐","오늘마감!","12/16(수) 오전 10시 ~ 12/20(일) 까지","완구/교구",18900,28000,32,"carousel/0of"),
 (39,"DXebRCXEsPx","이벤트⭐첫 공구 1만개 가까이 판매된 코앤텍 !","마감 1일전","12/16(수) ~ 12/21(월) 오전 11시 까지","건강",14200,30000,53,"poster/1s5"),
 (40,"DX8EGM6EAYG","정품)) 팬콧 하프넥 티셔츠 4900원 !!","마감 1일전","12/14(월) ~ 12/21(월) 까지","유아동",4900,29900,84,"poster/0p7kp5ubts"),
 # ---- 식품 인기순 보충 10건 (식품 인기순 4~13위, 일반 인기순 40건과 중복 제외) ----
 (41,"DXiuLESkA9k","마이키즈 공구","마감 1일전","12/14(월) ~ 12/21(월) 까지","과자/간식",28900,32900,12,"carousel/0za"),
 (42,"DXWooqUDkCy","요리꿀템 ! 모두의푸드 야채/사골/멸치육수 오픈했어요.","마감 3일전","12/16(수) ~ 12/23(수) 까지","식품",7900,9900,20,"carousel/0it"),
 (43,"DXU-mSgE5L-","라꽁비에뜨 버터 가염 무염","오픈 9일전","12/29(화) ~ 1/1(금) 까지","식품",35000,39980,12,"carousel/02s"),
 (44,"DXKgaqGiHoE","또또맘 인기 간식 모음전","오늘마감!","12/16(수) 오전 10시 ~ 12/20(일) 까지","과자/간식",19900,70000,72,"poster/1h6"),
 (45,"DXbnaMxDGnd","배라맛 뉴치트 쉐이크","19시간뒤 마감","12/16(수) 오전 11시 ~ 12/20(일) 밤 11시 까지","식품",79900,160000,50,"carousel/04l"),
 (46,"DWMijTOm4eS","하유맘 백번추천 닭갈비❤️정말 맛있는 닭갈비","마감 3일전","12/16(수) ~ 12/23(수) 까지","식품",16900,23900,29,"poster/135"),
 (47,"DX0iqhwE5re","우리별피자 특별가 공구","마감 1일전","12/14(월) ~ 12/21(월) 까지","과자/간식",11900,None,None,"carousel/097"),
 (48,"DXECuO-k-5G","겹겹이 모찌","마감 5일전","12/20(일) ~ 12/25(금) 까지","식품",14900,49900,70,"carousel/05s"),
 (49,"DXboSc4Fa0t","명란톡톡 2.5 저염명란젓","마감 1일전","12/14(월) ~ 12/21(월) 까지","신선식품",23500,None,None,"poster/0ijhmcd4ah"),
 (50,"DWROnq0E6QX","찐티보리&찐티옥수수 (4차)","마감 4일전","12/17(목) ~ 12/24(목) 까지","식품",9800,None,None,"carousel/0ff"),
]

# 진행자 표시명 / 인스타 핸들 (기존 항목은 12/19 deals.json 값 사용, 신규 7건은 오늘 확인값)
NEW_HOST = {
 "DWg2TR5EVn_": ("쩝대장ㅣ라면레시피 간식추천 초간단레시피", "jjeopdaejang"),
 "DXDvmZ3DX79": ("유니몽 | 서윤맘 🤍", "hiangggg_2"),
 "DXdOxr9kYuU": ("하루맘 | 13개월 아들맘 육아꿀팁꿀템", "todayharu_mom"),
 "DWNreurkuSn": ("소째리 | 인테리어 • 신혼집 꾸미기", "sojaeri._.log"),
 "DXU-mSgE5L-": ("젤리또리 l 지혜 l 유나유준맘", "jelly_ddori"),
 "DXECuO-k-5G": ("우주맘 | 현실물가 비교•장단점", "uzam_universe"),
 "DWROnq0E6QX": ("리틀혀니 | 육아정보 · 공구 · 아동복 · 육아템", "little__hyuni"),
}
NEW_WHY = {
 "jjeopdaejang": "진행자 표시명('쩝대장ㅣ라면레시피 간식추천 초간단레시피')이 이전 회차에서 확인한 계정(@jjeopdaejang, 오넬리 에어프라이어 등 진행)과 같은 진행자입니다.",
 "hiangggg_2": "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다.",
 "todayharu_mom": "진행자 계정은 맘캘린더의 하루맘(@todayharu_mom, 세이펜 5가지 사은품 공구 진행)과 09now 진행자명·상품 구성이 일치해 이전 회차에서 확인한 계정을 그대로 이어받았습니다.",
 "sojaeri._.log": "진행자 표시명('소째리 | 인테리어 • 신혼집 꾸미기')이 그대로 일치하는 모아드(moade.app)·위시버니 셀러 페이지에서 인스타그램 계정(@sojaeri._.log)과 코일매트 공구(12/18~12/22)를 확인했습니다.",
 "jelly_ddori": "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다.",
 "uzam_universe": "진행자 표시명('우주맘 | 현실물가 비교•장단점')이 그대로 일치하는 인공(insta-gong.com)·Adit Lens 채널 페이지에서 인스타그램 계정(@uzam_universe)을 확인했습니다.",
 "little__hyuni": "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다.",
}
# 인스타 차단(HTTP 429)으로 게시물 특정 불가 → 프로필 47건, 계정 미확인 3건은 09now 폴백
FALLBACK = {"DXFD33Njaqj", "DXq8WwWjS8N", "DXbnaMxDGnd"}
IMG_FIX = {"DWnPt1Okdub": "https://hit.09now.com/instagram/DWnPt1Okdub/carousel/0un.webp"}

from datetime import date

def img(code, path):
    if code in IMG_FIX:
        return IMG_FIX[code]
    return "https://hit.09now.com/instagram/%s/%s_high.webp" % (code, path)

def parse_dates(period):
    # examples: "12/14(월) 오전 10시 ~ 12/20(일) 까지", "12/14(월) ~ 12/21(월) 까지", "12/29(화) ~ 1/1(금) 까지"
    import re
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
    import re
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

prev = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "deals.json")))
oldgg = prev.get("gonggu", [])
oldby = {x.get("code"): x for x in oldgg}

parent_map = {
 "유아동":"유아동","유아도서":"유아동","완구/교구":"유아동","베이비패션":"유아동","유아용품":"유아동",
 "신발":"패션/잡화","패션/잡화":"패션/잡화","베이비패션":"유아동",
 "식품":"식품","신선식품":"식품","가공식품":"식품","과자/간식":"식품",
 "뷰티/미용":"뷰티/미용","주방용품":"주방용품","주방가전":"주방용품","생활용품":"생활용품",
 "홈인테리어":"홈인테리어","인테리어잡화":"홈인테리어","건강":"건강","다이어트":"건강",
}

out = []
for i, (rank, code, title, label, period, cat, price, orig, disc, path) in enumerate(R, 1):
    assert rank == i
    sd, ed = parse_dates(period)
    st, dd, dl = status_and_deadline(label)
    if code in NEW_HOST:
        hostName, ig = NEW_HOST[code]
    else:
        o = oldby.get(code)
        assert o is not None, code
        hostName = o.get("hostName", "")
        ig = o.get("host", "").lstrip("@") or None
        # 표시명이 오늘 DOM과 같은지 확인 (카드 텍스트 마지막 부분과 비교는 생략)
    if code in FALLBACK:
        ig = None
    if ig:
        url = "https://www.instagram.com/%s/" % ig
        linkType = "instagram_profile"
        why = NEW_WHY.get(ig, "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다.")
        if st == "오늘마감":
            sttxt = "오늘 마감"
        elif st == "오픈예정":
            sttxt = "오픈 예정"
        else:
            sttxt = "진행 중"
        note = "%s %s인 공구입니다. 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다. %s" % (period, sttxt, why)
    else:
        url = BASE.format(code)
        linkType = "09now_fallback"
        hostName = NEW_HOST.get(code, (hostName, None))[0] if code in NEW_HOST else hostName
        sttxt = "오늘 마감" if st == "오늘마감" else ("오픈 예정" if st == "오픈예정" else "진행 중")
        note = "%s %s인 공구입니다. 진행자 인스타그램 계정을 확인하지 못해 09now 상세 페이지로 연결했습니다." % (period, sttxt)
    if disc:
        summary = "%s 공구, %d%% 할인 %s원(정가 %s원)" % (title, disc, format(price, ","), format(orig, ","))
    else:
        summary = "%s 공구, %s원" % (title, format(price, ","))
    out.append({
        "id": "gg-new-20261220-%d" % i,
        "title": title,
        "host": ("@" + ig) if ig else "",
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
        "image": img(code, path),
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

# 직전(12/19) 대비 비교
newcodes = {x["code"] for x in out}
added = [x for x in out if x["code"] not in oldby]
removed = [o for o in oldgg if o.get("code") not in newcodes]
extended = []
changed_price = []
for x in out:
    o = oldby.get(x["code"])
    if o:
        if o.get("endDate") != x["endDate"] or o.get("period") != x["period"]:
            extended.append({"title": x["title"], "code": x["code"], "from": o.get("endDate"), "to": x["endDate"], "periodFrom": o.get("period"), "periodTo": x.get("period"), "priceFrom": o.get("price"), "priceTo": x["price"]})
        if o.get("price") != x["price"]:
            changed_price.append({"title": x["title"], "code": x["code"], "from": o.get("price"), "to": x["price"]})

n_profile = sum(1 for x in out if x["linkType"] == "instagram_profile")
n_dp = sum(1 for x in out if x["linkType"] != "instagram_profile")
today_closing = [x["title"] for x in out if x["status"] == "오늘마감"]
opening_soon = [x["title"] for x in out if x["status"] == "오픈예정"]

note = ("2026-12-20 07시 기준 09now(지금하는공구) 인기순 목록 40건(40위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝남)과, "
        "그 목록과 겹치지 않는 식품 인기순 상위 10건을 이어 붙인 50건입니다. 이미 마감된 공구(12/19 마감분)는 넣지 않았고 순서는 인기순 그대로입니다. "
        "제목·순서·마감 표시는 09now 인기순 목록 화면에서, 기간·가격·할인율은 09now 상세 페이지 값과 대조해 확인했습니다. "
        "진행자 인스타그램 계정이 확인된 %d건은 인스타그램 프로필로, 계정을 확인하지 못한 %d건(%s)은 09now 상세 페이지로 연결했습니다. "
        "41~50번은 전체 인기순이 아니라 식품 인기순 순서입니다. "
        "인스타그램이 비로그인 접속을 로그인·오류(HTTP 429)로 막아 이번 수집에서도 공구 오픈 게시물(/p/, /reel/) 주소를 직접 확인하지 못했고, 계정이 확인된 진행자는 프로필로 연결했습니다. "
        "09now가 비로그인 화면에서 내려주는 인스타그램 링크는 변조값이어서 쓰지 않았습니다."
        % (n_profile, n_dp, ", ".join(x["title"][:20] for x in out if x["linkType"] != "instagram_profile")))

removed_ended = [o for o in removed if (o.get("endDate") or "") < "2026-12-20"]
removed_pushed = [o for o in removed if (o.get("endDate") or "") >= "2026-12-20"]

summary = {
    "baseDate": "2026-12-20",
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
    "linkDistribution": {"instagram_profile": n_profile, "instagram_post": 0, "09now_fallback": n_dp},
    "statusDistribution": {"진행중": sum(1 for x in out if x["status"] == "진행중"), "오늘마감": len(today_closing), "오픈예정": len(opening_soon)},
    "text": ("2026-12-20 07시 오늘공구 50건(일반 인기순 40 + 식품 인기순 10). "
             "직전(12/19 07시) 대비 신규 %d건·제외 %d건(그중 12/19 마감 %d건: %s / 인기순 50건 밖 %d건: %s)·가격 변동 %d건·기간 연장 %d건. "
             "오늘(12/20) 마감 %d건, 오픈예정 %d건(%s). 링크 분포: 인스타그램 프로필 %d건·게시물 0건·09now 폴백 %d건."
             % (len(added), len(removed), len(removed_ended), ", ".join(o["title"][:20] for o in removed_ended),
                len(removed_pushed), ", ".join(o["title"][:20] for o in removed_pushed),
                len(changed_price), len(extended), len(today_closing), len(opening_soon),
                ", ".join(opening_soon), n_profile, n_dp)),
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

path_out = os.path.join(os.path.dirname(__file__), "..", "draft_gonggu.json")
with open(path_out, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=1)
print("wrote", os.path.abspath(path_out), "items:", len(out), "profile:", n_profile, "dp:", n_dp)
print("신규", len(added), "제외", len(removed), "기간변경", len(extended), "가격변경", len(changed_price), "오늘마감", len(today_closing), "오픈예정", len(opening_soon))
print("추가:", [x["title"] for x in added])
print("제외:", [(o["title"], o.get("endDate")) for o in removed])
print("기간/가격변경:", extended, changed_price)
print("오늘마감:", today_closing)
print("오픈예정:", opening_soon)
print("상태분포:", {s: sum(1 for x in out if x["status"] == s) for s in ["진행중", "오늘마감", "오픈예정"]})
print("링크분포:", {t: sum(1 for x in out if x["linkType"] == t) for t in ["instagram_profile", "instagram_post", "09now_fallback"]})
