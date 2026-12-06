#!/usr/bin/env python3
# 2026-12-07 07시 오늘공구 50건 draft 생성 (deals.json 덮어쓰지 않음)
import json, collections

NOW = "2026-12-07T07:12:00+09:00"
CHK = "2026-12-07 07:12"

src = json.load(open('deals.json'))
old = {g['id']: g for g in src['gonggu']}

# (id, deadline, dDay, status, rank, sourceRank)
plan = [
 ("gg-02",  "마감 5일전", "D-5", "진행중", 1, "인기순"),   # UGG 12/5~12/12
 ("gg-03",  "마감 2일전", "D-2", "진행중", 2, "인기순"),   # 가위 12/2~12/9
 ("gg-04",  "마감 3일전", "D-3", "진행중", 3, "인기순"),   # 호주어그 12/3~12/10
 ("gg-06",  "마감 3일전", "D-3", "진행중", 4, "인기순"),   # 튤립 12/3~12/10
 ("gg-05",  "마감 1일전", "D-1", "진행중", 5, "인기순"),   # 아넬라 12/1~12/8
 ("gg-07",  "마감 6일전", "D-6", "진행중", 6, "인기순"),   # 실리콘 투약병 12/6~12/13
 ("gg-new-20261206-3", "마감 5일전", "D-5", "진행중", 7, "인기순"),   # 비지북 12/5~12/12
 ("gg-10",  "마감 2일전", "D-2", "진행중", 8, "인기순"),   # 올핏 12/2~12/9
 ("gg-09",  "마감 3일전", "D-3", "진행중", 9, "인기순"),   # 도무스 가습기 12/3~12/10
 ("gg-new-20261206-2", "오늘마감!", "D-DAY", "오늘마감", 10, "인기순"),  # 낫또 12/5~12/7
 ("gg-11",  "마감 4일전", "D-4", "진행중", 11, "인기순"),  # 올유베베 12/4~12/11
 ("gg-12",  "마감 4일전", "D-4", "진행중", 12, "인기순"),  # 라꽁비에뜨 12/4~12/11
 ("gg-19",  "마감 4일전", "D-4", "진행중", 13, "인기순"),  # 오뜨베베 12/4~12/11
 ("gg-18",  "마감 3일전", "D-3", "진행중", 14, "인기순"),  # 괌 12/3~12/10
 ("gg-16",  "마감 1일전", "D-1", "진행중", 15, "인기순"),  # 포포라보 12/2~12/8
 ("gg-17",  "마감 5일전", "D-5", "진행중", 16, "인기순"),  # 아기경량패딩 12/5~12/12
 ("gg-new-20261206-4", "마감 1일전", "D-1", "진행중", 17, "인기순"),   # 파파허그 12/4~12/8
 ("gg-20",  "오픈 3일전", "오픈 D-3", "오픈예정", 18, "인기순"),  # 워셔블 러그 12/10~12/17
 ("gg-21",  "마감 1일전", "D-1", "진행중", 19, "인기순"),  # 호주 어그 신상 12/1~12/8
 ("gg-22",  "마감 3일전", "D-3", "진행중", 20, "인기순"),  # 명란톡톡 12/3~12/10
 ("gg-new-20261207-1", "오픈 1일전", "오픈 D-1", "오픈예정", 21, "인기순"),  # 오키나와 12/8~12/15
 ("gg-new-20261207-2", "마감 2일전", "D-2", "진행중", 22, "인기순"),  # 꿈비매트 12/6~12/9
 ("gg-23",  "마감 5일전", "D-5", "진행중", 23, "인기순"),  # 등원룩 12/5~12/12
 ("gg-33",  "마감 1일전", "D-1", "진행중", 24, "인기순"),  # 부산 롯데월드 12/2~12/8
 ("gg-27",  "마감 3일전", "D-3", "진행중", 25, "인기순"),  # 옴모크레용 12/3~12/10
 ("gg-32",  "마감 4일전", "D-4", "진행중", 26, "인기순"),  # 슈슈 12/4~12/11
 ("gg-34",  "마감 3일전", "D-3", "진행중", 27, "인기순"),  # 미니 실링기 12/3~12/10
 ("gg-28",  "마감 3일전", "D-3", "진행중", 28, "인기순"),  # 디즈니 수면조끼 12/3~12/10
 ("gg-25",  "오늘마감!", "D-DAY", "오늘마감", 29, "인기순"),  # 네오플램 12/7 오전 10시
 ("gg-15",  "마감 2일전", "D-2", "진행중", 30, "인기순"),  # 엄마랑벽그림 12/4~12/9
 ("gg-31",  "마감 4일전", "D-4", "진행중", 31, "인기순"),  # 몬테소리 12/4~12/11
 ("gg-new-20261206-5", "마감 5일전", "D-5", "진행중", 32, "인기순"),   # 벨벳 트레이닝복 12/5~12/12
 ("gg-36",  "마감 3일전", "D-3", "진행중", 33, "인기순"),  # 크리스마스선물 모음전 12/4~12/10
 ("gg-39",  "마감 2일전", "D-2", "진행중", 34, "인기순"),  # 아델파인트리 12/2~12/9
 ("gg-new-20261207-3", "오늘마감!", "D-DAY", "오늘마감", 35, "인기순"),  # 헬로디노 12/3~12/7 낮 12시
 ("gg-new-20261207-4", "마감 4일전", "D-4", "진행중", 36, "인기순"),  # 페이크 목폴라 12/4~12/11
 ("gg-new-20261207-5", "마감 2일전", "D-2", "진행중", 37, "인기순"),  # 마이키즈 구매인증 12/2~12/9
 ("gg-new-20261207-6", "마감 1일전", "D-1", "진행중", 38, "식품 인기순"),  # 웰케이 채수 12/6~12/8
 ("gg-new-20261206-7", "마감 4일전", "D-4", "진행중", 39, "식품 인기순"),  # 겹겹이찹쌀떡 12/4~12/11
 ("gg-41",  "마감 3일전", "D-3", "진행중", 40, "식품 인기순"),  # 우리별피자 12/3~12/10
 ("gg-42",  "마감 3일전", "D-3", "진행중", 41, "식품 인기순"),  # 경자국밥 12/3~12/10
 ("gg-43",  "마감 3일전", "D-3", "진행중", 42, "식품 인기순"),  # 생딸기 모찌 12/3~12/10
 ("gg-44",  "마감 3일전", "D-3", "진행중", 43, "식품 인기순"),  # 카니보어 비프칩 12/3~12/10
 ("gg-45",  "마감 3일전", "D-3", "진행중", 44, "식품 인기순"),  # 뉴케어 마이키즈 12/3~12/10
 ("gg-47",  "마감 2일전", "D-2", "진행중", 45, "식품 인기순"),  # 야채육수 12/2~12/9
 ("gg-new-20261206-8", "마감 2일전", "D-2", "진행중", 46, "식품 인기순"),  # 사토노유키 두부 12/2~12/9
 ("gg-48",  "마감 2일전", "D-2", "진행중", 47, "식품 인기순"),  # 명란김 12/2~12/9
 ("gg-new-20261207-7", "마감 2일전", "D-2", "진행중", 48, "생활용품 인기순"),  # 웜 스마일 핫팩 12/2~12/9
 ("gg-new-20261207-8", "마감 2일전", "D-2", "진행중", 49, "생활용품 인기순"),  # 위케어 가습마스크 12/2~12/9
 ("gg-new-20261207-9", "마감 2일전", "D-2", "진행중", 50, "주방용품 인기순"),  # 롤키친 지퍼백 12/2~12/9
]

new_items = {
 "gg-new-20261207-1": dict(
   title="5십만원대~ 일본 오키나와 여행 특가 공구",
   host="@lulu_camping", hostName="루루 l 캠핑 l 여행 LULU",
   category="해외여행", parentCategory="여행/티켓",
   price=569000, priceText="569,000원", originalPrice=880000, discount=35,
   period="12/8(화) 오전 11시 ~ 12/15(화) 까지",
   startDate="2026-12-08", endDate="2026-12-15",
   image="https://hit.09now.com/instagram/DXA4RWFi6Fh/carousel/0yz.jpg",
   url="https://www.instagram.com/lulu_camping/", linkType="instagram_profile",
   summary="일본 오키나와 여행 특가 공구, 35% 할인 569,000원(정가 880,000원)",
   note="12/8(화) 오전 11시 오픈 예정입니다. 진행자 루루(@lulu_camping) 인스타그램 프로필로 연결했습니다."),
 "gg-new-20261207-2": dict(
   title="꿈비매트 반값공구",
   host="@luv.pero", hostName="빼로맘 | 임신 • 육아 꿀팁",
   category="유아용품", parentCategory="유아동",
   price=287300, priceText="287,300원", originalPrice=620000, discount=54,
   period="12/6(일) 오전 10시 ~ 12/9(수) 까지",
   startDate="2026-12-06", endDate="2026-12-09",
   image="https://hit.09now.com/instagram/DXdijL3kOpE/poster/0r0tlw7fnf.jpg",
   url="https://www.instagram.com/luv.pero/", linkType="instagram_profile",
   summary="꿈비 클린롤매트 반값 공구, 54% 할인 287,300원(정가 620,000원)",
   note="진행자 빼로맘(@luv.pero) 인스타그램 프로필에 12월 6일 꿈비 클린롤매트 공구 안내가 걸려 있어 프로필로 연결했습니다."),
 "gg-new-20261207-3": dict(
   title="오전마감🌟헬로디노 러닝타워 유아 디딤대 9차",
   host="@mipp.ju", hostName="미쁘주 · 장주혜 | 리빙 · 육아템",
   category="유아용품", parentCategory="유아동",
   price=82900, priceText="82,900원", originalPrice=109900, discount=25,
   period="12/3(목) ~ 12/7(월) 낮 12시 까지",
   startDate="2026-12-03", endDate="2026-12-07",
   image="https://hit.09now.com/instagram/DXWd6fdmyZa/poster/104.jpg",
   url="https://www.instagram.com/mipp.ju/", linkType="instagram_profile",
   summary="헬로디노 러닝타워 유아 디딤대 9차 공구, 25% 할인 82,900원(정가 109,900원)",
   note="오늘 낮 12시 마감입니다. 9차 오픈 게시물을 특정하지 못해 진행자 미쁘주(@mipp.ju) 인스타그램 프로필로 연결했습니다."),
 "gg-new-20261207-4": dict(
   title="페이크 목폴라 반목폴라 두가지 공구OPEN",
   host="@jun_s2_56", hostName="봄해쭈니맘👶",
   category="베이비패션", parentCategory="유아동",
   price=4800, priceText="4,800원", originalPrice=31700, discount=85,
   period="12/4(금) ~ 12/11(금) 까지",
   startDate="2026-12-04", endDate="2026-12-11",
   image="https://hit.09now.com/instagram/DWNoaHGDa6N/carousel/09c.jpg",
   url="https://www.instagram.com/jun_s2_56/", linkType="instagram_profile",
   summary="아기 페이크·반목폴라 공구, 85% 할인 4,800원(정가 31,700원)",
   note="진행자 봄해쭈니맘의 실제 계정(@jun_s2_56, 팔로워 429명)을 확인해 프로필로 연결했습니다. 12/4 오픈 게시물은 프로필에서 특정하지 못했습니다."),
 "gg-new-20261207-5": dict(
   title="마이키즈 구매인증 이벤트",
   host="", hostName="으노맘 | 데일리으노마켓",
   category="유아동", parentCategory="유아동",
   price=27900, priceText="27,900원", originalPrice=34900, discount=20,
   period="12/2(수) ~ 12/9(수) 밤 11시 까지",
   startDate="2026-12-02", endDate="2026-12-09",
   image="https://hit.09now.com/instagram/DXWekgLA9Ct/carousel/06e_high.webp",
   url="https://www.09now.com/dp/DXWekgLA9Ct", linkType="09now",
   summary="뉴케어 마이키즈 구매인증 이벤트, 20% 할인 27,900원(정가 34,900원)",
   note="09now에 표시된 계정(euno._.slmmy)은 변조된 값이라 실제 인스타그램을 확인하지 못했습니다. 모아드에는 데일리으노마켓 @euno._.mommy로 나오지만 인스타그램에서 계정 페이지가 열리지 않아 09now 상세로 연결했습니다."),
 "gg-new-20261207-6": dict(
   title="웰케이 우리아이채수",
   host="@lucky__jihoo", hostName="럭키지후🍀 육아템•살림템•공구맛집",
   category="식품", parentCategory="식품",
   price=13000, priceText="13,000원", originalPrice=15000, discount=13,
   period="12/6(일) ~ 12/8(화) 까지",
   startDate="2026-12-06", endDate="2026-12-08",
   image="https://hit.09now.com/instagram/DWfRWEOk4-G/poster/0ibexz59qf.jpg",
   url="https://www.instagram.com/lucky__jihoo/", linkType="instagram_profile",
   summary="무염 우리 아이 채수 공구, 13% 할인 13,000원(정가 15,000원)",
   note="진행자 럭키지후(@lucky__jihoo) 인스타그램 프로필 상단에 '진행중 우리 아이 채수' 공구 안내가 있어 프로필로 연결했습니다."),
 "gg-new-20261207-7": dict(
   title="매년 공구마다 주문폭주!🔥2026 웜 스마일 핫팩",
   host="@haune_always", hostName="하유네 ꔚ yumi Sim🍀",
   category="생활용품", parentCategory="생활용품",
   price=9900, priceText="9,900원", originalPrice=13900, discount=29,
   period="12/2(수) ~ 12/9(수) 까지",
   startDate="2026-12-02", endDate="2026-12-09",
   image="https://hit.09now.com/instagram/DWfDxhY/post.jpg".replace("DWfDxhY/post.jpg","DWdXhY-xfhp/poster/95v.jpg"),
   url="https://www.instagram.com/haune_always/", linkType="instagram_profile",
   summary="아이도 쥘 수 있는 미니 핫팩부터 대형까지, 1박스 9,900원(정가 13,900원)",
   note="진행자 하유네(@haune_always) 인스타그램 프로필로 연결했습니다."),
 "gg-new-20261207-8": dict(
   title="위케어 가습마스크 10매",
   host="@rami_eun.j", hostName="라미마켓🌈 슈슈엘르",
   category="생활용품", parentCategory="생활용품",
   price=5900, priceText="5,900원", originalPrice=8900, discount=34,
   period="12/2(수) 오전 9시 ~ 12/9(수) 까지",
   startDate="2026-12-02", endDate="2026-12-09",
   image="https://hit.09now.com/instagram/DXElpgii22S/carousel/0cj.jpg",
   url="https://www.instagram.com/rami_eun.j/", linkType="instagram_profile",
   summary="국내생산 휴대용 가습마스크 10매, 34% 할인 5,900원(정가 8,900원)",
   note="진행자 라미마켓 슈슈엘르(@rami_eun.j) 인스타그램 프로필로 연결했습니다."),
 "gg-new-20261207-9": dict(
   title="롤키친⭐스탠딩 더블 지퍼백 (총230매)",
   host="", hostName="",
   category="주방용품", parentCategory="주방용품",
   price=18900, priceText="18,900원", originalPrice=22900, discount=17,
   period="12/2(수) ~ 12/9(수) 오전 11시 까지",
   startDate="2026-12-02", endDate="2026-12-09",
   image="https://hit.09now.com/instagram/DX7-1XPkI_w/carousel/0df.jpg",
   url="https://www.09now.com/dp/DX7-1XPkI_w", linkType="09now",
   summary="롤키친 스탠딩 더블 지퍼백 소형~왕특대형 총 230매, 17% 할인 18,900원",
   note="09now 상세에 진행자 인스타그램 계정이 표시되지 않아 09now 상세로 연결했습니다."),
}

out = []
for gid, deadline, dday, status, rank, srank in plan:
    if gid in new_items:
        g = dict(new_items[gid])
        g.update({"id": gid, "buyUrl": "https://www.09now.com/go/" + g["url"].rsplit('/',1)[-1] if g["linkType"]=="09now" else "https://www.09now.com/go/" + g["image"].split('/instagram/')[1].split('/')[0]})
        code = g["image"].split('/instagram/')[1].split('/')[0]
        g["code"] = code
        g["buyUrl"] = "https://www.09now.com/go/" + code
        g["refUrl"] = "https://www.09now.com/dp/" + code
    else:
        g = dict(old[gid])
    g.update({"deadline": deadline, "dDay": dday, "status": status,
              "rank": rank, "sourceRank": srank, "checked": CHK})
    g.setdefault("priceText", f'{g["price"]:,}원')
    out.append(g)

ids = [g["id"] for g in out]
assert len(out) == 50, len(out)
assert len(set(ids)) == 50, [k for k,v in collections.Counter(ids).items() if v>1]

draft = {"gonggu": out,
         "gongguUpdatedAt": NOW,
         "gongguLinkCheckedAt": NOW,
         "gongguNote": src.get("gongguNote","")}
json.dump(draft, open('draft_gonggu.json','w'), ensure_ascii=False, indent=1)

print("saved", len(out))
for g in out:
    print(g["rank"], g["id"], g["status"], g["dDay"], g["deadline"], "|", g["linkType"], "|", g["title"][:28])
