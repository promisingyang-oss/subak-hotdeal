#!/usr/bin/env python3
# 최종 보정: 시각(미래 금지)·gongguNote 정확화
import json, collections

old = {g['id']: g for g in json.load(open('../../deals.json'))['gonggu']}
P = '../../draft_gonggu.json'
d = json.load(open(P))
gg = d['gonggu']

NOW = "2026-12-08T07:08:00+09:00"
CHK = "2026-12-08 07:08"
for g in gg:
    g['checked'] = CHK
d['gongguUpdatedAt'] = NOW
d['gongguLinkCheckedAt'] = NOW

# 롤키친 지퍼백: 오늘 09now가 진행자를 '하유네'로 표시하고, 하유네 공식몰(haune.co.kr)에서 같은
# 상품(230매 18,900원·17%)을 판매 중임을 확인 → 09now 폴백에서 확인된 진행자 프로필로 승격
rk = [x for x in gg if x['id'] == 'gg-new-20261207-9'][0]
rk['host'] = '@haune_always'
rk['hostName'] = '하유네 ꔚ yumi Sim🍀'
rk['url'] = 'https://www.instagram.com/haune_always/'
rk['linkType'] = 'instagram_profile'
rk['note'] = ('09now에 진행자가 하유네로 표시되고, 하유네 공식몰(haune.co.kr)에서 같은 롤키친 스탠딩 더블 지퍼백 230매를 18,900원(17%)에 판매 중인 것을 확인해 '
               '진행자 하유네(@haune_always) 인스타그램 프로필로 연결했습니다. 이번 12/7 회차 게시물은 특정하지 못했습니다.')

L = {"gg-02": "UGG 어그", "gg-03": "주방가위", "gg-05": "아넬라 퓨레·떡뻥", "gg-04": "호주어그(닌자초퍼)",
 "gg-06": "튤립사운드북", "gg-new-20261206-3": "비지북", "gg-07": "실리콘 투약병", "gg-new-20261208-1": "유아피아노",
 "gg-10": "올핏", "gg-09": "도무스 가습기", "gg-11": "올유베베", "gg-12": "라꽁비에뜨 버터",
 "gg-19": "오뜨베베", "gg-18": "괌 호텔", "gg-new-20261206-4": "파파허그 마스크", "gg-new-20261207-1": "오키나와 여행",
 "gg-17": "아기 경량패딩", "gg-16": "포포라보", "gg-new-20261208-2": "야물야물 다중지능", "gg-20": "워셔블 온감 러그",
 "gg-21": "호주 어그 신상 마켓", "gg-22": "명란톡톡", "gg-new-20261207-2": "꿈비매트", "gg-23": "등원룩 패딩조끼",
 "gg-33": "부산 롯데월드 숙소", "gg-27": "옴모크레용", "gg-34": "미니 실링기", "gg-15": "엄마랑 벽그림",
 "gg-32": "슈슈 조거팬츠", "gg-31": "몬테소리 교구", "gg-28": "디즈니 수면조끼", "gg-new-20261206-5": "벨벳 트레이닝복",
 "gg-new-20261208-3": "커플 파자마 4종", "gg-36": "크리스마스선물 모음전", "gg-new-20261207-5": "마이키즈 구매인증",
 "gg-39": "아델파인트리", "gg-new-20261207-4": "페이크 목폴라", "gg-new-20261208-4": "추피 한글 179종",
 "gg-new-20261206-7": "겹겹이찹쌀떡", "gg-41": "우리별피자", "gg-42": "경자국밥", "gg-new-20261207-6": "웰케이 채수",
 "gg-43": "생딸기 모찌", "gg-44": "카니보어 비프칩", "gg-new-20261206-8": "사토노유키 두부", "gg-47": "모두의푸드 육수",
 "gg-45": "뉴케어 마이키즈", "gg-new-20261207-7": "웜 스마일 핫팩", "gg-new-20261207-8": "위케어 가습마스크",
 "gg-new-20261207-9": "롤키친 지퍼백"}

changed = [g for g in gg if g['id'] in old and (old[g['id']]['period'] != g['period'] or old[g['id']]['code'] != g['code'])]
new = [g for g in gg if g['id'] not in old]
ids_now = {g['id'] for g in gg}
dropped = [k for k in old if k not in ids_now]

st = collections.Counter(x['status'] for x in gg)
lt = collections.Counter(x['linkType'] for x in gg)

today_close = ", ".join(L[x['id']] for x in gg if x['status'] == '오늘마감')
preopen = ", ".join(f"{L[x['id']]}({x['deadline']})" for x in gg if x['status'] == '오픈예정')

note = (
 "지금하는공구(09now.com) '지금 뜨는 공구' 인기순 39건에, 인기순과 겹치지 않는 식품 인기순 8건·생활용품 2건·주방용품 1건을 이어 붙인, "
 "2026-12-08 07:08 회차에 실제 브라우저로 확인한 50건입니다. "
 f"오늘(12/8) 기준 진행 중 {st['진행중']}건·오늘 마감 {st['오늘마감']}건({today_close})·오픈 예정 {st['오픈예정']}건({preopen})입니다. "
 "12/7에 끝난 3건(낫또 어린이집 네임스티커·네오플램 베큐씰·헬로디노 러닝타워 9차)은 빼고, "
 f"새로 인기순에 든 {len(new)}건({', '.join(L[x['id']] for x in new)})을 넣었습니다. "
 "어제 있던 명란김은 12/7~12/14로 아직 진행 중이지만 인기순으로 50건을 채우는 순서에서 밀려 이번 회차에는 빠졌습니다. "
 f"카드 링크는 공구 오픈을 알리는 인스타그램 게시물 {lt['instagram_post']}건, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 보내는 {lt['instagram_profile']}건, "
 f"진행자 계정을 확인하지 못해 09now 상세로 보내는 {lt['09now']}건({', '.join(L[x['id']] for x in gg if x['linkType']=='09now')})입니다. "
 f"회차가 바뀐 {len(changed)}건({', '.join(L[x['id']] for x in changed)})은 상품·가격·기간을 오늘 값으로 다시 맞췄고, 새 회차 게시물을 아직 특정하지 못해 링크는 기존 진행자 프로필(또는 같은 상품의 직전 게시물)을 그대로 두었습니다. "
 "09now는 비로그인 화면에서 진행자 아이디와 '인스타에서 보기' 링크를 변조해 내려주므로(오늘도 09now 표시 계정이 olijini_4→ocinini_4, jun_s2_56→jun_s4_96처럼 바뀌어 보임) 진행자 계정은 모아드·맘캘린더·모아공구로 대조해 확인했습니다. "
 "오늘은 인스타그램이 로그인 화면으로 넘겨 새 게시물 주소를 직접 열어 확인하지 못해, 새로 넣은 항목은 확인된 진행자 프로필로만 연결했습니다. "
 "가격·할인율·기간은 09now 표시값 그대로이며 옵션·수량에 따라 실제 결제가가 달라질 수 있습니다."
)
d['gongguNote'] = note

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print("변경 회차", len(changed), "신규", len(new), "제외", dropped)
print(note)
