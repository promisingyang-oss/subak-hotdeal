# -*- coding: utf-8 -*-
"""2026-12-18 07시 오늘공구 50건 수집 → subak-hotdeal/work/draft_gonggu.json"""
import json, os, datetime, subprocess

NOW = "2026-12-18T07:11:00+09:00"
CHECKED = "2026-12-18 07:11"
BASE = "https://www.09now.com/dp/{}"
GO = "https://www.09now.com/go/{}"

# (code, title, host_display, ig_handle_or_None, price, orig, disc,
#  period, startDate, endDate, status, deadline, dDay, category, parentCategory, imgpath)
R = [
 ("DXnFpymELwq","비나잇 가열식 가습기","스너블홈☁️🫧 | 육아 • 리빙 • 홈쿡","__snubble.home",179000,259000,31,"12/14(월) 오전 10시 ~ 12/20(일) 까지","2026-12-14","2026-12-20","진행중","마감 2일전","D-2","유아동","유아동","carousel/5vm"),
 ("DX5sNubFwh9","블루래빗 골라담기 1만원대 핫딜(-40%)🔥","빼로맘 | 임신 • 육아 꿀팁","luv.pero",19200,32000,40,"12/17(목) ~ 12/20(일) 오전 9시 까지","2026-12-17","2026-12-20","진행중","마감 2일전","D-2","유아용품","유아동","poster/0og8f25kl7"),
 ("DWyQwNjDye3","블루래빗 반값공구 핫딜 골라담기","빼로맘 | 임신 • 육아 꿀팁","luv.pero",19200,32000,40,"12/17(목) ~ 12/20(일) 오전 9시 까지","2026-12-17","2026-12-20","진행중","마감 2일전","D-2","유아도서","유아동","poster/0nvav6d86y"),
 ("DWEz6n7k3Wp","요즘 제일 핫한 가위죠!!❤️ 1개만 구매해도 6,900원에 무료배송‼️","하유네 ꔚ yumi Sim🍀","haune_always",6900,11900,42,"12/16(수) ~ 12/23(수) 오전 10시 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","주방용품","주방용품","poster/1do"),
 ("DWnPt1Okdub","미니깜찍 전시리즈 선택구매","유니몽 | 서윤맘 🤍","hiangggg_2",31850,45500,30,"12/17(목) 낮 12시 ~ 12/21(월) 까지","2026-12-17","2026-12-21","진행중","마감 3일전","D-3","완구/교구","유아동","carousel/0un"),
 ("DWVOsUPEtyf","아티바바블럭 (3차)","리틀혀니 | 육아정보 · 공구 · 아동복 · 육아템","little__hyuni",23800,None,None,"12/14(월) ~ 12/18(금) 까지","2026-12-14","2026-12-18","오늘마감","오늘마감","D-DAY","유아동","유아동","carousel/0h5"),
 ("DWaLXmTjxjm","🎀오뜨베베 아기옷 공구 모음전🎀","봄해쭈니맘👶","jun_s2_56",11700,49000,76,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","베이비패션","유아동","carousel/0vb"),
 ("DWTwcfkktxt","호주어그 미국어그 어그 공구","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",90200,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","신발","패션/잡화","poster/0wcm1x5hrb"),
 ("DWbt7JNgqjV","리틀홈 마트놀이 주방놀이 청소놀이","젤리또리 l 지혜 l 유나유준맘","jelly_ddori",26900,None,None,"12/17(목) ~ 12/20(일) 까지","2026-12-17","2026-12-20","진행중","마감 2일전","D-2","완구/교구","유아동","poster/0dxec1arqx"),
 ("DWV7-xAkSZY","비지북🎅 크리스마스 특가🎄","봄해쭈니맘👶","jun_s2_56",49000,129000,62,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","완구/교구","유아동","carousel/0my"),
 ("DWe8gSUEVak","튤립사운드북 & 아이스크림봉봉","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",32650,73520,56,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","유아도서","유아동","carousel/0xr"),
 ("DXBWYQvEhO2","[1+2 이벤트] 킨즈 마이베이비북 교육용 소근육 발달 몬테소리 학습 교구책 + 사은품: 마이리틀팜 or 곰돌이 베이비북 선택+ 만능연필 (10EA)","유니몽 | 서윤맘 🤍","hiangggg_2",49800,108000,54,"12/17(목) 오전 11시 ~ 12/23(수) 까지","2026-12-17","2026-12-23","진행중","마감 5일전","D-5","완구/교구","유아동","carousel/0gk"),
 ("DWIZpIyjjlh","블루래빗 반값 골라담기 베스트 12종","빼로맘 | 임신 • 육아 꿀팁","luv.pero",19200,32000,40,"12/17(목) ~ 12/20(일) 오전 9시 까지","2026-12-17","2026-12-20","진행중","마감 2일전","D-2","완구/교구","유아동","poster/0f7xbu2bf8"),
 ("DX6xvSGjRfJ","한정수량🍀5만원대 세사온라인 어린이집 낮잠이불 단독특가","미쁘주 · 장주혜 | 리빙 · 육아템","mipp.ju",59000,198000,70,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","유아동","유아동","poster/1bi"),
 ("DWJ1zNcSZi_","옴모크레용","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",21900,59900,63,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","완구/교구","유아동","poster/0rbmpr7ke4"),
 ("DXn2vddgg4w","오넬리 스팀 에어프라이어","쩝대장ㅣ라면레시피 간식추천 초간단레시피","jjeopdaejang",339000,499000,32,"12/17(목) 오전 10시 ~ 12/20(일) 까지","2026-12-17","2026-12-20","진행중","마감 2일전","D-2","주방가전","주방용품","poster/05c7vnjoue"),
 ("DXW6OUaz8k4","벨베이비 자석블럭","하짱네🏡 | 꿀팁 • 육아살림템 | 김지수","hazzang_tips",79650,209000,62,"12/18(금) 오전 10시 ~ 12/20(일) 까지","2026-12-18","2026-12-20","오픈예정","오늘 오픈","오픈 D-DAY","유아동","유아동","carousel/0l2"),
 ("DW2eLY6Dej9","호주 어그 신상 최대보유 마켓 🔥","오늘희","oneulhee",71100,217800,67,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","신발","패션/잡화","carousel/0fc"),
 ("DX0WYm-kxH7","👩‍🍳 우디푸디 주방놀이 (소꿉놀이계의 에르메스 / 내장 자석 🧲 프리미엄 소재)","다미랜드 | 다미맘🤍 몬테소리·책육아·육아꿀팁","in_damiland",55000,220000,75,"12/15(화) ~ 12/18(금) 까지","2026-12-15","2026-12-18","오늘마감","오늘마감","D-DAY","유아동","유아동","poster/03136ngxnv"),
 ("DXYfV-dkg7z","추피 한글 & 영어 전집","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",178500,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","유아도서","유아동","poster/0rn9kp0xeq"),
 ("DXTF8XBD2DD","플레이맥스 과일자르기 소꿉놀이장난감 장난감카트","실버맘 | 실속있는 육아템 추천 🤍","silvermom.zip",19900,40000,50,"12/19(토) ~ 12/22(화) 까지","2026-12-19","2026-12-22","오픈예정","오픈 1일전","오픈 D-1","유아동","유아동","carousel/09n"),
 ("DXq8WwWjS8N","다원몬테소리 원목 명칭 퍼즐","윤우",None,18900,28000,32,"12/16(수) 오전 10시 ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 2일전","D-2","완구/교구","유아동","carousel/0of"),
 ("DX9trjUC8jj","파파허그 유아용 마스크","무끼 | 육아·먹거리·자기관리","mukizm",7000,8500,18,"12/14(월) ~ 12/18(금) 까지","2026-12-14","2026-12-18","오늘마감","오늘마감","D-DAY","유아용품","유아동","poster/01sga7ru8h"),
 ("DXFD33Njaqj","뉴치트 쉐이크","공지원 | 현실적인 자기관리✨",None,147900,320000,54,"12/16(수) 오전 11시 ~ 12/21(월) 까지","2026-12-16","2026-12-21","진행중","마감 3일전","D-3","다이어트","건강","carousel/0r9"),
 ("DXOq0sMmjJ6","블랙 프라이데이 2차","시앙제이 정서연 | 84년생 아들맘","chien__j",31300,99000,68,"12/12(토) 낮 12시 ~ 12/19(토) 밤 11시 까지","2026-12-12","2026-12-19","진행중","마감 1일전","D-1","패션/잡화","패션/잡화","carousel/0q5"),
 ("DXnjlGBkdG8","바브레 디딤대","젤리또리 l 지혜 l 유나유준맘","jelly_ddori",29800,45000,34,"12/16(수) 오전 10시 ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 2일전","D-2","유아용품","유아동","poster/0hqphs010c"),
 ("DXHi392iXkQ","난각번호 1번란 오복란","빵소리ㅣ신상, 신메뉴 리뷰ㅣ여수 현지인 정보","bbangsori",7900,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","신선식품","식품","carousel/0fm"),
 ("DX3wXTBizD7","올리브영 1위 앰플 1+1 핫딜 ! ❤️","하유네 ꔚ yumi Sim🍀","haune_always",24900,48000,48,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","뷰티/미용","뷰티/미용","poster/18r"),
 ("DXNzkaYvenU","킨즈 마이 베이비북 비지북","─── 예준 | 𝒀𝒆𝒋𝒖𝒏 ───",None,49800,108000,54,"12/16(수) ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 2일전","D-2","유아동","유아동","carousel/08h"),
 ("DXW3NtLkUqt","노벨티 노 숏 유광 패딩 (90-150,성인S,M,L)","유니몽 | 서윤맘 🤍","hiangggg_2",59800,None,None,"12/17(목) ~ 12/21(월) 까지","2026-12-17","2026-12-21","진행중","마감 3일전","D-3","유아동","유아동","carousel/15g"),
 ("DWbVyunkzgm","아넬라 퓨레 연말 특가 공구","으노맘 | 데일리으노마켓","euno._.mommy",36500,81600,55,"12/16(수) 오전 10시 ~ 12/22(화) 까지","2026-12-16","2026-12-22","진행중","마감 4일전","D-4","유아동","유아동","carousel/0g2"),
 ("DXGGIGTgTDZ","뉴컬러 출시 [시즌3] 데일리 텀블러 350ml/450ml","하유네 ꔚ yumi Sim🍀","haune_always",8900,15900,44,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","생활용품","생활용품","poster/1is"),
 ("DXEkfoMEWPB","경자국밥 4+1 (순대국밥, 돼지국밥)","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",6900,9900,30,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","가공식품","식품","carousel/1lg"),
 ("DXVhvD8ExzB","🎹 뮐러 아기피아노 / 🎁단독 혜택 전원 에그쉐이커 증정, 피아노 매트 선착순)","다미랜드 | 다미맘🤍 몬테소리·책육아·육아꿀팁","in_damiland",89000,188000,53,"12/14(월) ~ 12/18(금) 까지","2026-12-14","2026-12-18","오늘마감","오늘마감","D-DAY","완구/교구","유아동","poster/1bx"),
 ("DXOYMslDf1c","추피 보드북","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",97500,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","유아도서","유아동","poster/0ekcd8v3ri"),
 ("DWBKRrlCuXX","사이즈고민없는⭐올핏","하유네 ꔚ yumi Sim🍀","haune_always",6900,9900,30,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","유아도서","유아동","poster/14e"),
 ("DXYLBwVkSlZ","(EBS방영) 까이유 한글&영어 보드북 시리즈","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",53900,153000,65,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","유아도서","유아동","poster/0jwhu5kbji"),
 ("DXgyhrVEXhI","달로티 국민 프리미엄기저귀백팩 기저귀가방","아이러브유니 | 김해•부산 근교 아이랑 갈만한 곳","181213_hy",55800,80000,30,"12/11(금) 오전 8시 ~ 12/18(금) 까지","2026-12-11","2026-12-18","오늘마감","오늘마감","D-DAY","유아동","유아동","carousel/0va"),
 ("DXebRCXEsPx","이벤트⭐첫 공구 1만개 가까이 판매된 코앤텍 !","하유네 ꔚ yumi Sim🍀","haune_always",14200,30000,53,"12/16(수) ~ 12/21(월) 오전 11시 까지","2026-12-16","2026-12-21","진행중","마감 3일전","D-3","건강","건강","poster/1s5"),
 ("DXg2FmkjQhU","국민 엄마 턱받이, 오보기 오픈!","두두홈(자두호두) | 쌍둥이 현실육아 · 육아템","jaduhodu.home",29800,31800,6,"12/17(목) 오전 10시 ~ 12/19(토) 까지","2026-12-17","2026-12-19","진행중","마감 1일전","D-1","유아동","유아동","carousel/0en"),
 # ---- 식품 인기순 보충 10건 ----
 ("DWlV42OkjWJ","13겹 요즘제일핫한 겹겹이찹쌀떡 핫딜 택배로 편하게‼️","윈윈픽 WINWINPICK 다이어트 이너뷰티 에스테틱화장품","hr914",14900,78000,81,"12/11(금) ~ 12/18(금) 까지","2026-12-11","2026-12-18","오늘마감","오늘마감","D-DAY","과자/간식","식품","poster/1dd"),
 ("DXiuLESkA9k","마이키즈 공구","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",28900,32900,12,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","과자/간식","식품","carousel/0za"),
 ("DX0iqhwE5re","우리별피자 특별가 공구","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",11900,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","과자/간식","식품","carousel/097"),
 ("DXWooqUDkCy","요리꿀템 ! 모두의푸드 야채/사골/멸치육수 오픈했어요.","하유네 ꔚ yumi Sim🍀","haune_always",7900,9900,20,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","식품","식품","carousel/0it"),
 ("DXbnaMxDGnd","배라맛 뉴치트 쉐이크","공지원 | 현실적인 자기관리✨",None,79900,160000,50,"12/16(수) 오전 11시 ~ 12/20(일) 밤 11시 까지","2026-12-16","2026-12-20","진행중","마감 2일전","D-2","식품","식품","carousel/04l"),
 ("DXKgaqGiHoE","또또맘 인기 간식 모음전","하이얀 | 삼남매 육아 •살림","iam.hayan",19900,70000,72,"12/16(수) 오전 10시 ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 2일전","D-2","과자/간식","식품","poster/1h6"),
 ("DWMijTOm4eS","하유맘 백번추천 닭갈비❤️정말 맛있는 닭갈비","하유네 ꔚ yumi Sim🍀","haune_always",16900,23900,29,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","식품","식품","poster/135"),
 ("DXboSc4Fa0t","명란톡톡 2.5 저염명란젓","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",23500,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 3일전","D-3","신선식품","식품","poster/0ijhmcd4ah"),
 ("DXdabmgz_fy","밥도둑 종결❤️명란김","하유네 ꔚ yumi Sim🍀","haune_always",9500,11500,17,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","식품","식품","poster/2jv"),
 ("DWBghp2m5An","호빵과 찐빵의 장점만 모아~모아~❤️불란서 우유찐빵","하유네 ꔚ yumi Sim🍀","haune_always",10900,14900,27,"12/16(수) ~ 12/23(수) 오전 11시 까지","2026-12-16","2026-12-23","진행중","마감 5일전","D-5","식품","식품","poster/1ts"),
]

NEW_IG = {"hiangggg_2", "jaduhodu.home"}
IMG_FIX = {"DWnPt1Okdub": "https://hit.09now.com/instagram/DWnPt1Okdub/carousel/0un.webp"}

def img(code, path):
    if code in IMG_FIX:
        return IMG_FIX[code]
    return "https://hit.09now.com/instagram/%s/%s_high.webp" % (code, path)

out = []
for i, (code, title, hostName, ig, price, orig, disc, period, sd, ed, status, deadline, dDay, cat, pcat, path) in enumerate(R, 1):
    if ig:
        url = "https://www.instagram.com/%s/" % ig
        linkType = "instagram_profile"
        if ig in NEW_IG:
            why = "진행자명과 취급 상품이 같은 인포크링크 페이지에서 인스타그램 계정을 확인했습니다."
        else:
            why = "진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다."
        note = "%s %s인 공구입니다. 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다. %s" % (period, ("오늘 마감" if status == "오늘마감" else ("오픈 예정" if status == "오픈예정" else "진행 중")), why)
    else:
        url = BASE.format(code)
        linkType = "09now_fallback"
        note = "%s %s인 공구입니다. 진행자 인스타그램 계정을 확인하지 못해 09now 상세 페이지로 연결했습니다." % (period, ("오늘 마감" if status == "오늘마감" else ("오픈 예정" if status == "오픈예정" else "진행 중")))
    if disc:
        summary = "%s 공구, %d%% 할인 %s원(정가 %s원)" % (title, disc, format(price, ","), format(orig, ","))
    else:
        summary = "%s 공구, %s원" % (title, format(price, ","))
    out.append({
        "id": "gg-new-20261218-%d" % i,
        "title": title,
        "host": ("@" + ig) if ig else "",
        "hostName": hostName,
        "category": cat,
        "parentCategory": pcat,
        "price": price,
        "priceText": format(price, ",") + "원",
        "originalPrice": orig,
        "discount": disc,
        "period": period,
        "status": status,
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
        "deadline": deadline,
        "dDay": dDay,
        "summary": summary,
        "note": note,
    })

# 기존 deals.json 대비 비교
old = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "deals.json")))
oldgg = old.get("gonggu", [])
oldby = {x.get("code"): x for x in oldgg}
newcodes = {x["code"] for x in out}
added = [x for x in out if x["code"] not in oldby]
removed = [x for x in oldgg if x.get("code") not in newcodes]
extended = []
for x in out:
    o = oldby.get(x["code"])
    if o and o.get("endDate") and x["endDate"] and o["endDate"] != x["endDate"]:
        extended.append({"title": x["title"], "code": x["code"], "from": o["endDate"], "to": x["endDate"], "priceFrom": o.get("price"), "priceTo": x["price"]})
changed_price = [{"title": x["title"], "code": x["code"], "from": oldby[x["code"]].get("price"), "to": x["price"]} for x in out if x["code"] in oldby and oldby[x["code"]].get("price") != x["price"]]

n_profile = sum(1 for x in out if x["linkType"] == "instagram_profile")
n_dp = sum(1 for x in out if x["linkType"] != "instagram_profile")

note = ("2026-12-18 07시 기준 09now(지금하는공구) 인기순 목록 40건(40위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝남)과, "
        "그 목록과 겹치지 않는 식품 인기순 상위 10건을 이어 붙인 50건입니다. 이미 마감된 공구(12/17 마감분)는 넣지 않았고 순서는 인기순 그대로입니다. "
        "제목·순서·마감 표시는 09now 인기순 목록 화면에서, 기간·가격·할인율은 09now 상세 페이지 값과 대조해 확인했습니다. "
        "진행자 인스타그램 계정이 확인된 %d건은 인스타그램 프로필로, 계정을 확인하지 못한 %d건(%s)은 09now 상세 페이지로 연결했습니다. "
        "41~50번은 전체 인기순이 아니라 식품 인기순 순서입니다. "
        "인스타그램이 비로그인 접속을 로그인 화면으로 넘겨 이번 수집에서는 공구 오픈 게시물(/p/, /reel/) 주소를 직접 확인하지 못했고, 계정이 확인된 진행자는 프로필로 연결했습니다. "
        "09now가 비로그인 화면에서 내려주는 인스타그램 링크는 변조값이어서 쓰지 않았습니다."
        % (n_profile, n_dp, ", ".join(x["title"][:20] for x in out if x["linkType"] != "instagram_profile")))

payload = {
    "gongguUpdatedAt": NOW,
    "gongguLinkCheckedAt": NOW,
    "gongguNote": note,
    "gonggu": out,
    "gongguDiff": {
        "newCount": len(added),
        "removedCount": len(removed),
        "extendedCount": len(extended),
        "newTitles": [x["title"] for x in added],
        "removedTitles": [o["title"] for o in removed],
        "extended": extended,
        "priceChanged": changed_price,
        "summary": ("직전(12/17 07시) 목록 50건과 비교해 신규 %d건·제외 %d건·기간연장 %d건, 가격 변동 %d건입니다. "
                    "제외된 %d건은 12/17 마감이거나(6건) 인기순 50건 밖으로 밀린 공구입니다. "
                    % (len(added), len(removed), len(extended), len(changed_price), len(removed))
                    + ("가격이 내려간 공구: " + ", ".join("%s %s원→%s원" % (c["title"][:20], format(c["from"], ","), format(c["to"], ",")) for c in changed_price) + ". " if changed_price else "")
                    + ("기간이 늘어난 공구: " + ", ".join("%s %s→%s" % (e["title"][:20], e["from"], e["to"]) for e in extended) + "." if extended else "기간이 늘어난 공구는 없습니다.")),
    },
}

path_out = os.path.join(os.path.dirname(__file__), "..", "draft_gonggu.json")
with open(path_out, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=1)
print("wrote", os.path.abspath(path_out), "items:", len(out), "profile:", n_profile, "dp:", n_dp)
print("신규", len(added), "제외", len(removed), "기간변경", len(extended), "가격변경", len(changed_price))
print("제외:", [o["title"] for o in removed][:60])
print("기간변경:", extended)
