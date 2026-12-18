# -*- coding: utf-8 -*-
"""2026-12-19 07시 오늘공구 50건 수집 → subak-hotdeal/work/draft_gonggu.json"""
import json, os, urllib.request

NOW = "2026-12-19T07:15:00+09:00"
CHECKED = "2026-12-19 07:15"
BASE = "https://www.09now.com/dp/{}"
GO = "https://www.09now.com/go/{}"

# (code, title, host_display, ig_handle_or_None, price, orig, disc,
#  period, startDate, endDate, status, deadline, dDay, category, parentCategory, imgpath)
R = [
 # ---- 09now 인기순 1~40위 (지하공 Pick 제외) ----
 ("DXnFpymELwq","비나잇 가열식 가습기","스너블홈☁️🫧 | 육아 • 리빙 • 홈쿡","__snubble.home",179000,259000,31,"12/14(월) 오전 10시 ~ 12/20(일) 까지","2026-12-14","2026-12-20","진행중","마감 1일전","D-1","유아동","유아동","carousel/5vm"),
 ("DX5sNubFwh9","블루래빗 골라담기 1만원대 핫딜(-40%)🔥","빼로맘 | 임신 • 육아 꿀팁","luv.pero",19200,32000,40,"12/17(목) ~ 12/20(일) 오전 9시 까지","2026-12-17","2026-12-20","진행중","마감 1일전","D-1","유아용품","유아동","poster/0og8f25kl7"),
 ("DXB4jTsT5yr","터블 다목적 발포 세정제","스너블홈☁️🫧 | 육아 • 리빙 • 홈쿡","__snubble.home",21900,58000,62,"12/18(금) 오전 10시 ~ 12/22(화) 까지","2026-12-18","2026-12-22","진행중","마감 3일전","D-3","유아동","유아동","carousel/0id"),
 ("DWEz6n7k3Wp","요즘 제일 핫한 가위죠!!❤️ 1개만 구매해도 6,900원에 무료배송‼️","하유네 ꔚ yumi Sim🍀","haune_always",6900,11900,42,"12/16(수) ~ 12/23(수) 오전 10시 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","주방용품","주방용품","poster/1do"),
 ("DXW6OUaz8k4","벨베이비 자석블럭","하짱네🏡 | 꿀팁 • 육아살림템 | 김지수","hazzang_tips",79650,209000,62,"12/18(금) 오전 10시 ~ 12/20(일) 까지","2026-12-18","2026-12-20","진행중","마감 1일전","D-1","유아동","유아동","carousel/0l2"),
 ("DWyQwNjDye3","블루래빗 반값공구 핫딜 골라담기","빼로맘 | 임신 • 육아 꿀팁","luv.pero",19200,32000,40,"12/17(목) ~ 12/20(일) 오전 9시 까지","2026-12-17","2026-12-20","진행중","마감 1일전","D-1","유아도서","유아동","poster/0nvav6d86y"),
 ("DWTwcfkktxt","호주어그 미국어그 어그 공구","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",90200,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","신발","패션/잡화","poster/0wcm1x5hrb"),
 ("DWnPt1Okdub","미니깜찍 전시리즈 선택구매","유니몽 | 서윤맘 🤍","hiangggg_2",31850,45500,30,"12/17(목) 낮 12시 ~ 12/21(월) 까지","2026-12-17","2026-12-21","진행중","마감 2일전","D-2","완구/교구","유아동","carousel/0un"),
 ("DWV7-xAkSZY","비지북🎅 크리스마스 특가🎄","봄해쭈니맘👶","jun_s2_56",49000,129000,62,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","완구/교구","유아동","carousel/0my"),
 ("DWaLXmTjxjm","🎀오뜨베베 아기옷 공구 모음전🎀","봄해쭈니맘👶","jun_s2_56",11700,49000,76,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","베이비패션","유아동","carousel/0vb"),
 ("DWJ1340ESKg","블루래빗 9천원대부터 핫딜 골라담기(베스트12종)","빼로맘 | 임신 • 육아 꿀팁","luv.pero",19200,32000,40,"12/17(목) ~ 12/20(일) 오전 9시 까지","2026-12-17","2026-12-20","진행중","마감 1일전","D-1","완구/교구","유아동","poster/0jfslkfs16"),
 ("DWbt7JNgqjV","리틀홈 마트놀이 주방놀이 청소놀이","젤리또리 l 지혜 l 유나유준맘","jelly_ddori",26900,None,None,"12/17(목) ~ 12/20(일) 까지","2026-12-17","2026-12-20","진행중","마감 1일전","D-1","완구/교구","유아동","poster/0dxec1arqx"),
 ("DWe8gSUEVak","튤립사운드북 & 아이스크림봉봉","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",32650,73520,56,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","유아도서","유아동","carousel/0xr"),
 ("DX6xvSGjRfJ","한정수량🍀5만원대 세사온라인 어린이집 낮잠이불 단독특가","미쁘주 · 장주혜 | 리빙 · 육아템","mipp.ju",59000,198000,70,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","유아동","유아동","poster/1bi"),
 ("DW2eLY6Dej9","호주 어그 신상 최대보유 마켓 🔥","오늘희","oneulhee",71100,217800,67,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","신발","패션/잡화","carousel/0fc"),
 ("DXdc688k_TB","톰 투앤티업+글로우 앰플 최저가 open!","이천쀼 leecheonbbu","lee.cheon.couple",179000,398000,55,"12/17(목) ~ 12/20(일) 까지","2026-12-17","2026-12-20","진행중","마감 1일전","D-1","뷰티/미용","뷰티/미용","poster/09p6i4eo2m"),
 ("DWJ1zNcSZi_","옴모크레용","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",21900,59900,63,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","완구/교구","유아동","poster/0rbmpr7ke4"),
 ("DXBWYQvEhO2","[1+2 이벤트] 킨즈 마이베이비북 교육용 소근육 발달 몬테소리 학습 교구책 + 사은품: 마이리틀팜 or 곰돌이 베이비북 선택+ 만능연필 (10EA)","유니몽 | 서윤맘 🤍","hiangggg_2",49800,108000,54,"12/17(목) 오전 11시 ~ 12/23(수) 까지","2026-12-17","2026-12-23","진행중","마감 4일전","D-4","완구/교구","유아동","carousel/0gk"),
 ("DXA4yd8EauT","👩‍🍳 우디푸디 주방놀이 (소꿉놀이계의 에르메스 / 내장 자석 🧲 프리미엄 소재)","다미랜드 | 다미맘🤍 몬테소리·책육아·육아꿀팁","in_damiland",55000,220000,75,"12/15(화) ~ 12/20(일) 까지","2026-12-15","2026-12-20","진행중","마감 1일전","D-1","유아동","유아동","poster/1hc"),
 ("DWIZpIyjjlh","블루래빗 반값 골라담기 베스트 12종","빼로맘 | 임신 • 육아 꿀팁","luv.pero",19200,32000,40,"12/17(목) ~ 12/20(일) 오전 9시 까지","2026-12-17","2026-12-20","진행중","마감 1일전","D-1","완구/교구","유아동","poster/0f7xbu2bf8"),
 ("DXTF8XBD2DD","플레이맥스 과일자르기 소꿉놀이장난감 장난감카트","실버맘 | 실속있는 육아템 추천 🤍","silvermom.zip",19900,40000,50,"12/19(토) ~ 12/22(화) 까지","2026-12-19","2026-12-22","진행중","마감 3일전","D-3","유아동","유아동","carousel/09n"),
 ("DXdHU-zCrQ9","킨즈 마이 베이비북 비지북","─── 예준 | 𝒀𝒆𝒋𝒖𝒏 ───","yj0421.0",49800,108000,54,"12/16(수) ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 1일전","D-1","유아동","유아동","carousel/0nh"),
 ("DWbVyunkzgm","아넬라 퓨레 연말 특가 공구","으노맘 | 데일리으노마켓","euno._.mommy",36500,81600,55,"12/16(수) 오전 10시 ~ 12/22(화) 까지","2026-12-16","2026-12-22","진행중","마감 3일전","D-3","유아동","유아동","carousel/0g2"),
 ("DXW3NtLkUqt","노벨티 노 숏 유광 패딩 (90-150,성인S,M,L)","유니몽 | 서윤맘 🤍","hiangggg_2",59800,None,None,"12/17(목) ~ 12/21(월) 까지","2026-12-17","2026-12-21","진행중","마감 2일전","D-2","유아동","유아동","carousel/15g"),
 ("DXHi392iXkQ","난각번호 1번란 오복란","빵소리ㅣ신상, 신메뉴 리뷰ㅣ여수 현지인 정보","bbangsori",7900,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","신선식품","식품","carousel/0fm"),
 ("DXOq0sMmjJ6","블랙 프라이데이 2차","시앙제이 정서연 | 84년생 아들맘","chien__j",31300,99000,68,"12/12(토) 낮 12시 ~ 12/19(토) 밤 11시 까지","2026-12-12","2026-12-19","오늘마감","오늘마감","D-DAY","패션/잡화","패션/잡화","carousel/0q5"),
 ("DXnjlGBkdG8","바브레 디딤대","젤리또리 l 지혜 l 유나유준맘","jelly_ddori",29800,45000,34,"12/16(수) 오전 10시 ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 1일전","D-1","유아용품","유아동","poster/0hqphs010c"),
 ("DXGGIGTgTDZ","뉴컬러 출시 [시즌3] 데일리 텀블러 350ml/450ml","하유네 ꔚ yumi Sim🍀","haune_always",8900,15900,44,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","생활용품","생활용품","poster/1is"),
 ("DXYfV-dkg7z","추피 한글 & 영어 전집","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",178500,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","유아도서","유아동","poster/0rn9kp0xeq"),
 ("DXFD33Njaqj","뉴치트 쉐이크","공지원 | 현실적인 자기관리✨",None,147900,320000,54,"12/16(수) 오전 11시 ~ 12/21(월) 까지","2026-12-16","2026-12-21","진행중","마감 2일전","D-2","다이어트","건강","carousel/0r9"),
 ("DXq8WwWjS8N","다원몬테소리 원목 명칭 퍼즐","윤우",None,18900,28000,32,"12/16(수) 오전 10시 ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 1일전","D-1","완구/교구","유아동","carousel/0of"),
 ("DXn2vddgg4w","오넬리 스팀 에어프라이어","쩝대장ㅣ라면레시피 간식추천 초간단레시피","jjeopdaejang",339000,499000,32,"12/17(목) 오전 10시 ~ 12/20(일) 까지","2026-12-17","2026-12-20","진행중","마감 1일전","D-1","주방가전","주방용품","poster/05c7vnjoue"),
 ("DWBKRrlCuXX","사이즈고민없는⭐올핏","하유네 ꔚ yumi Sim🍀","haune_always",6900,9900,30,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","홈인테리어","홈인테리어","poster/14e"),
 ("DWgpCYYJBxc","UGG호주 정품어그 (온 가족 커플어그💖)","유누유노맘 | 육아 큐레이터 | 윤선혜 🎀","yunu_uno",55000,345000,84,"12/18(금) ~ 12/25(금) 까지","2026-12-18","2026-12-25","진행중","마감 6일전","D-6","패션/잡화","패션/잡화","carousel/0w9"),
 ("DXEkfoMEWPB","경자국밥 4+1 (순대국밥, 돼지국밥)","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",6900,9900,30,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","가공식품","식품","carousel/1lg"),
 ("DXpa_eZP4aB","휴대용 미니 실링기❤️코드리스 휴대용 무선 실링기","하유네 ꔚ yumi Sim🍀","haune_always",10900,21800,50,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","주방용품","주방용품","poster/180"),
 ("DX3wXTBizD7","올리브영 1위 앰플 1+1 핫딜 ! ❤️","하유네 ꔚ yumi Sim🍀","haune_always",24900,48000,48,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","뷰티/미용","뷰티/미용","poster/18r"),
 ("DX8EGM6EAYG","정품)) 팬콧 하프넥 티셔츠 4900원 !!","아동복공구 육아용품공구 아동복핫딜 유아복 l 노아모아","_noa.moa",4900,29900,84,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","유아동","유아동","poster/0p7kp5ubts"),
 ("DXOYMslDf1c","추피 보드북","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",97500,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","유아도서","유아동","poster/0ekcd8v3ri"),
 ("DXebRCXEsPx","이벤트⭐첫 공구 1만개 가까이 판매된 코앤텍 !","하유네 ꔚ yumi Sim🍀","haune_always",14200,30000,53,"12/16(수) ~ 12/21(월) 오전 11시 까지","2026-12-16","2026-12-21","진행중","마감 2일전","D-2","건강","건강","poster/1s5"),
 # ---- 식품 인기순 보충 10건 (식품 인기순 3~12위, 일반 인기순 40건과 중복 제외) ----
 ("DXiuLESkA9k","마이키즈 공구","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",28900,32900,12,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","과자/간식","식품","carousel/0za"),
 ("DXKgaqGiHoE","또또맘 인기 간식 모음전","하이얀 | 삼남매 육아 •살림","iam.hayan",19900,70000,72,"12/16(수) 오전 10시 ~ 12/20(일) 까지","2026-12-16","2026-12-20","진행중","마감 1일전","D-1","과자/간식","식품","poster/1h6"),
 ("DXWooqUDkCy","요리꿀템 ! 모두의푸드 야채/사골/멸치육수 오픈했어요.","하유네 ꔚ yumi Sim🍀","haune_always",7900,9900,20,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","식품","식품","carousel/0it"),
 ("DXbnaMxDGnd","배라맛 뉴치트 쉐이크","공지원 | 현실적인 자기관리✨",None,79900,160000,50,"12/16(수) 오전 11시 ~ 12/20(일) 밤 11시 까지","2026-12-16","2026-12-20","진행중","마감 1일전","D-1","식품","식품","carousel/04l"),
 ("DX0iqhwE5re","우리별피자 특별가 공구","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",11900,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","과자/간식","식품","carousel/097"),
 ("DWMijTOm4eS","하유맘 백번추천 닭갈비❤️정말 맛있는 닭갈비","하유네 ꔚ yumi Sim🍀","haune_always",16900,23900,29,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","식품","식품","poster/135"),
 ("DXboSc4Fa0t","명란톡톡 2.5 저염명란젓","닌자초퍼 꼬비도비 선풍기 냉감이불 공구중","olijini_4",23500,None,None,"12/14(월) ~ 12/21(월) 까지","2026-12-14","2026-12-21","진행중","마감 2일전","D-2","신선식품","식품","poster/0ijhmcd4ah"),
 ("DXDBI5xAsL0","✨깜짝 이벤트 연장✨ 경자국밥은 진리❤️","하유네 ꔚ yumi Sim🍀","haune_always",6900,9900,30,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","식품","식품","carousel/2tc"),
 ("DXdabmgz_fy","밥도둑 종결❤️명란김","하유네 ꔚ yumi Sim🍀","haune_always",9500,11500,17,"12/16(수) ~ 12/23(수) 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","식품","식품","poster/2jv"),
 ("DWBghp2m5An","호빵과 찐빵의 장점만 모아~모아~❤️불란서 우유찐빵","하유네 ꔚ yumi Sim🍀","haune_always",10900,14900,27,"12/16(수) ~ 12/23(수) 오전 11시 까지","2026-12-16","2026-12-23","진행중","마감 4일전","D-4","식품","식품","poster/1ts"),
]

NEW_IG = {"lee.cheon.couple", "yj0421.0"}   # 이번 회차 신규 확인
WHY_NEW = {
    "lee.cheon.couple": "진행자명('이천쀼 leecheonbbu')과 상품·기간·할인이 일치하는 82market 공구 게시물(12/17~12/20, 55%)에 표시된 인스타그램 계정(@lee.cheon.couple)으로 확인했습니다.",
    "yj0421.0": "진행자 표시명('─── 예준 | 𝒀𝒆𝒋𝒖𝒏 ───')이 그대로 일치하는 모아드(moade.app) 셀러 페이지에서 인스타그램 계정(@yj0421.0, 최근 베이비북 공구 2026-12-09)으로 확인했습니다.",
}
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
            why = WHY_NEW[ig]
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
        "id": "gg-new-20261219-%d" % i,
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
        extended.append({"title": x["title"], "code": x["code"], "from": o["endDate"], "to": x["endDate"], "periodFrom": o.get("period"), "periodTo": x.get("period"), "categoryFrom": o.get("category"), "categoryTo": x.get("category"), "priceFrom": o.get("price"), "priceTo": x["price"]})
changed_price = [{"title": x["title"], "code": x["code"], "from": oldby[x["code"]].get("price"), "to": x["price"]} for x in out if x["code"] in oldby and oldby[x["code"]].get("price") != x["price"]]

n_profile = sum(1 for x in out if x["linkType"] == "instagram_profile")
n_dp = sum(1 for x in out if x["linkType"] != "instagram_profile")
today_closing = [x["title"] for x in out if x["status"] == "오늘마감"]
soon1 = sum(1 for x in out if x["deadline"] == "마감 1일전")

note = ("2026-12-19 07시 기준 09now(지금하는공구) 인기순 목록 40건(40위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝남)과, "
        "그 목록과 겹치지 않는 식품 인기순 상위 10건을 이어 붙인 50건입니다. 이미 마감된 공구(12/18 마감분)는 넣지 않았고 순서는 인기순 그대로입니다. "
        "제목·순서·마감 표시는 09now 인기순 목록 화면에서, 기간·가격·할인율은 09now 상세 페이지 값과 대조해 확인했습니다. "
        "진행자 인스타그램 계정이 확인된 %d건은 인스타그램 프로필로, 계정을 확인하지 못한 %d건(%s)은 09now 상세 페이지로 연결했습니다. "
        "41~50번은 전체 인기순이 아니라 식품 인기순 순서입니다. "
        "인스타그램이 비로그인 접속을 로그인 화면으로 넘겨 이번 수집에서도 공구 오픈 게시물(/p/, /reel/) 주소를 직접 확인하지 못했고, 계정이 확인된 진행자는 프로필로 연결했습니다. "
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
        "todayClosingCount": len(today_closing),
        "todayClosingTitles": today_closing,
        "summary": ("직전(12/18 07시) 목록 50건과 비교해 신규 %d건·제외 %d건·가격 변동 %d건입니다. "
                    "제외된 %d건 중 12/18 마감이 6건(아티바바블럭, 우디푸디 주방놀이 구코드, 파파허그 유아용 마스크, 뮐러 아기피아노, 달로티 기저귀가방, 13겹 겹겹이찹쌀떡), 인기순 50건 밖으로 밀린 공구가 3건(킨즈 마이 베이비북 비지북 구코드, 까이유 보드북, 국민 엄마 턱받이)입니다. "
                    "신규 %d건 중 우디푸디 주방놀이(DXA4yd8EauT, 12/15~12/20)와 킨즈 마이 베이비북 비지북(DXdHU-zCrQ9)은 어제 항목이 새 코드로 다시 올라온 것이고, '경자국밥은 진리' 연장분(DXDBI5xAsL0)은 일반 인기순 35위 '경자국밥 4+1'(DXEkfoMEWPB)과 같은 진행자의 별도 공구입니다. "
                    "오늘(12/19) 마감은 %d건(%s)입니다. "
                    % (len(added), len(removed), len(changed_price), len(removed), len(added), len(today_closing), ", ".join(today_closing))
                    + ("가격이 바뀐 공구: " + ", ".join("%s %s원→%s원" % (c["title"][:20], format(c["from"], ","), format(c["to"], ",")) for c in changed_price) + ". " if changed_price else "가격이 바뀐 공구는 없습니다. ")
                    + ("기간이 늘어난 공구 %d건: " % len(extended) + ", ".join("%s %s→%s(%s → %s)" % (e["title"][:20], e["from"], e["to"], e.get("periodFrom"), e.get("periodTo")) for e in extended) + ". (우디푸디 주방놀이는 구코드 종료 후 새 코드로 12/20까지 올라와 '신규'로 집계되어 이 기간연장 목록에는 빠졌습니다.)" if extended else "기간이 늘어난 공구는 없습니다.")), 
    },
}

path_out = os.path.join(os.path.dirname(__file__), "..", "draft_gonggu.json")
with open(path_out, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=1)
print("wrote", os.path.abspath(path_out), "items:", len(out), "profile:", n_profile, "dp:", n_dp)
print("신규", len(added), "제외", len(removed), "기간변경", len(extended), "가격변경", len(changed_price), "오늘마감", len(today_closing))
print("추가:", [x["title"] for x in added])
print("제외:", [o["title"] for o in removed])
print("기간변경:", extended)
print("가격변경:", changed_price)
print("오늘마감:", today_closing)
print("마감 1일전:", soon1)
