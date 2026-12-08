#!/usr/bin/env python3
# 2026-12-08 12:00 회차 업데이트: 25건 확인(교체 1), 라이브 제거 6 · 보충 6
import json, shutil, os

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(base)

shutil.copy('deals.json', 'work/deals.backup.1200_1208.json')
shutil.copy('index.html', 'work/index.backup.1200_1208.html')
shutil.copy('SOURCES.md', 'work/SOURCES.backup.1200_1208.md')

d = json.load(open('deals.json'))
deals = d['deals']
byid = {x['id']: x for x in deals}

def recheck(did, t, extra):
    x = byid[did]
    x['checked'] = t
    x['sourceNote'] = x['sourceNote'] + ' · 2026-12-08 %s 재확인(%s)' % (t[11:], extra)
    return x

# 1) 짱죽 (G마켓) 24,510·5% 유지
x = recheck('new-20261201-19', '2026-12-08 12:03', '24,510원 쿠폰가·5%(25,800원) 유지, 무료배송 CJ')
x['condition'] = '쿠폰가 · 무료배송(CJ) · 실온 이유식 골고루 8팩 · 상품평 0'

# 2) 델리 세라믹 가위 (G마켓) 유지
x = recheck('new-20261201-20', '2026-12-08 12:03', '14,080원·20%(17,600원) 유지, 배송 3,000원(3만↑무료), 내일 12/9(수) 출발')
x['condition'] = '14,080원 · 배송비 3,000원(30,000원 이상 무료) · 내일 12/9(수) 출발'

# 3) 네이쳐러브메레 흡착식판 (G마켓) 유지
x = recheck('new-20261201-14', '2026-12-08 12:03', '21,200원 쿠폰가·20%(26,500원) 유지, 무료배송 한진, 오늘출발 15시 전, 12/10(목) 90%')
x['condition'] = '쿠폰가 · 무료배송(한진) · 흡착식판 모음전 · 오늘출발 15시 전 · 12/10(목) 도착 90%'

# 4) 신세계푸드 부대찌개 (오늘의집) 유지
x = recheck('new-20261205-02', '2026-12-08 12:03', '16,400원·53%(34,900원) 유지, 무료배송, 리뷰 172, 12/10(목) 이내 98%')
x['condition'] = '무료배송 · 남해 마늘 부대찌개 250g×4팩 · 리뷰 172 · 12/10(목) 이내 98%'

# 5) 키즈꼬모 부우부우 (쿠팡) 유지
x = recheck('new-20261202-04', '2026-12-08 12:05', '11,740원·48%(22,900원) 유지, 상품평 284, 무료배송, 내일(수) 12/9')
x['condition'] = '기모 상하복 · 정가 22,900원 · 무료배송 · 내일(수) 12/9 도착'

# 6) 오즈키즈 히트플러스 (무신사) 유지
x = recheck('new-20261201-08', '2026-12-08 12:04', '12,900원·39%(21,000원) 유지, 후기 47(4.8)')
x['condition'] = '무료배송 · 히트플러스 실내복 상하복 · 후기 47(4.8)'

# 7) 홈앤키즈 계란쿠키 (쿠팡) 유지
x = recheck('new-20261207-02', '2026-12-08 12:06', '5,730원·26%(7,800원) 유지, 10g당 573원, 상품평 1,500, 내일(수) 12/9')

# 8) 푸마 키즈 롱패딩 (무신사) 유지
x = recheck('new-20261129-25', '2026-12-08 12:05', '121,470원·49%(239,000원) 유지')

# 10) 폴햄키즈 터틀넥 (무신사) 유지
x = recheck('new-20261207-03', '2026-12-08 12:05', '8,420원·72%(29,900원) 유지, 후기 4(5.0)')

# 11) 베어파우 히커리 (무신사) 유지
x = recheck('new-20261203-05', '2026-12-08 12:05', '35,700원·55%(79,000원) 유지, 후기 4(5.0)')

# 12) 마더케이 흡착식판 (쿠팡) 유지
x = recheck('new-20261201-04', '2026-12-08 12:06', '와우 19,350원·58%(46,600원)·1개당 9,675원 유지, 일반 21,500원, 상품평 652, 내일(수) 12/9')

# 13) 매홍 군고구마말랭이 (쿠팡) 13,550(28%) → 12,820(32%) 인하, 와우 회원 전용
x = byid['new-20261130-14']
x.update({
    'price': 12820, 'disc': 32, 'unitValue': 3205,
    'condition': '와우 회원 전용 · 무료배송 · 80g 5팩(400g) · 내일(수) 12/9 새벽 7시 전 도착',
    'note': '무농약 고구마 100% 군고구마말랭이 80g×5팩. 19,000원 → 12,820원(32%, 100g당 3,205원). 12:07 확인 시 13,550원(28%)에서 730원 내렸고, 수량 선택이 비활성·버튼이 "로켓와우 신청하기"로 바뀌어 와우 회원 전용 판매입니다.',
})
recheck('new-20261130-14', '2026-12-08 12:07', '12,820원·32%(19,000원, 100g당 3,205원) — 13,550원(28%)에서 730원 인하, 와우 회원 전용(수량 선택 비활성), 상품평 3,482, 내일(수) 12/9 새벽 도착')

# 14) 건국우유 멸균우유 (쿠팡) 유지, 도착일 갱신
x = recheck('new-20261129-27', '2026-12-08 12:07', '15,640원·21%(20,000원, 100ml당 326원) 유지, 상품평 9,954, 모레(목) 12/10 도착 예정')
x['condition'] = '200ml 24입 · 100ml당 326원 · 모레(목) 12/10 도착 예정'

# 15) 지구로운 12종세트 (쿠팡) 유지
x = recheck('new-20261129-10', '2026-12-08 12:08', '39,030원·34%(60,000원, 10g당 488원) 유지, 상품평 2,456, 내일(수) 12/9')
x['condition'] = '무료배송 · 12종 400g · 내일(수) 12/9 도착'

# 16) 뽀로로 밀크맛 24개 (쿠팡) 유지
x = recheck('new-20261204-03', '2026-12-08 12:08', '24개 옵션 15,790원·49%(31,200원, 100ml당 280원) 유지, 상품평 39,115, 내일(수) 12/9')

# 17) 바나나 (쿠팡) 유지
x = recheck('new-20261129-34', '2026-12-08 12:09', '5,900원·54%(12,900원, 100g당 421원) 유지, 상품평 1,052, 모레(목) 12/10')

# 18) 맛있는우유GT (쿠팡) 16,090(23%) → 15,460(26%) 인하
x = byid['new-20261129-26']
x.update({
    'price': 15460, 'disc': 26, 'unitValue': 322,
    'condition': '무료배송 · 200ml 24개 · 100ml당 322원 · 내일(수) 12/9 도착',
    'note': '멸균우유 200ml 24개. 20,900원 → 15,460원(26%, 100ml당 322원)으로 16,090원(23%)에서 630원 내렸습니다. 같은 상품 72개 옵션은 42,130원(32%, 100ml당 293원)으로 대용량이 100ml당 더 쌉니다. 상품평 123,252개.',
})
recheck('new-20261129-26', '2026-12-08 12:09', '24개 15,460원·26%(20,900원, 100ml당 322원) — 16,090원에서 630원 인하, 72개 42,130원(100ml당 293원), 상품평 123,252, 내일(수) 12/9')

# 19) 요미몬 멀티보드 (쿠팡) 유지
x = recheck('new-20261129-16', '2026-12-08 12:09', '49,800원·37%(79,800원) 유지, 상품평 969, 내일(수) 12/9')

# 20) 임페리얼드림XO 3단계 2개 (쿠팡) 유지
x = recheck('new-20261208-2', '2026-12-08 12:10', '2개 44,000원(1캔 22,000원, 100g당 2,750원) 유지, 3개 66,000원·1개 22,900원 병존, 상품평 53,671, 내일(수) 12/9')

# 21) 오실롯 E57E58 셋업 (무신사) 유지
x = recheck('new-20261203-07', '2026-12-08 12:10', '55,200원·52%(115,000원) 유지, 후기 6(4.8), 키즈 세트 1위')

# 22) 오실롯 E77 팬츠 (무신사) 유지
x = recheck('new-20261203-03', '2026-12-08 12:11', '28,320원·52%(59,000원) 유지, 후기 43(4.7)')

# 23) 킨도 뉴올데이 (오늘의집) 유지
x = recheck('new-20261208-1', '2026-12-08 12:04', '59,800원·27%(82,000원, 1팩당 14,950원) 유지, 리뷰 438, 구매 4위, 12/10(목) 93%')

# 24) 앱솔루트 명작 2단계 3캔 (오늘의집) 유지
x = recheck('new-20261204-01', '2026-12-08 12:04', '67,500원·24%(89,700원, 100g당 2,813원) 유지, 17:00까지 결제 시 오늘 출발, 12/10(목) 90%')
x['condition'] = '무료배송 · 정가 89,700원 · 800g × 3캔 · 17:00 까지 결제 시 오늘 출발 · 12/10(목) 이내 도착 90%'

# 25) 엠엠즈 파자마 (29CM) 유지
x = recheck('new-20261202-08', '2026-12-08 12:04', '25,420원·49%(49,800원) 유지, 배송비 3,000원(6만↑무료), 리뷰 1')

# 9) 오즈초미니 부츠 18,900(53%) → 29,900(25%) 인상 → 교체
idx = next(i for i, v in enumerate(deals) if v['id'] == 'new-20261207-01')
deals[idx] = {
    'id': 'new-20261208-4',
    'name': '오즈키즈 캐슈넛 털안감 부츠',
    'brand': '오즈키즈',
    'price': 21330,
    'was': 40000,
    'disc': 47,
    'unitLabel': '',
    'unitValue': None,
    'unitBase': None,
    'unitWord': '',
    'badges': ['무료배송'],
    'condition': '무료배송 · 캐슈넛 털안감 부츠 · 후기 63(4.9) · 오늘 22시까지 결제 시 내일(수) 도착보장',
    'source': '무신사',
    'sourceNote': '47% 할인(정가 40,000원 → 21,330원) · 결산 빅세일 타임특가 D-8 · 후기 63(4.9) · 컬러 브라운/블랙 · 150~220mm · 무신사 회원 무료배송 · 오늘 22시까지 결제 시 내일(수) 도착보장 · 2026-12-08 12:11 확인',
    'checked': '2026-12-08 12:11',
    'url': 'https://www.musinsa.com/products/5661722',
    'refUrl': '',
    'note': '오즈키즈 캐슈넛 털안감 부츠. 40,000원 → 21,330원(47%) 타임특가, 후기 63개 평점 4.9. 교체사유: 기존 오즈초미니 털안감 부츠가 18,900원(53%) → 29,900원(25%)으로 11,000원 인상.',
    'ages': ['kids'],
    'cat': '키즈',
    'emoji': '🥾',
    'image': 'https://image.msscdn.net/images/goods_img/20251029/5661722/5661722_17617255201471_500.jpg',
    'addedAt': '2026-12-08T12:11:00+09:00',
}

# ---- 라이브: 12:0x 기준 이미 시작한 방송 제거 ----
remove = ['lv-20261208-115', 'lv-20261208-49', 'lv-20261208-96', 'lv-20261208-97', 'lv-20261208-98', 'lv-20261208-43']
before = len(d['lives'])
d['lives'] = [l for l in d['lives'] if l['id'] not in remove]
print('lives removed:', before - len(d['lives']))

new_lives = [
    {
        'id': 'lv-20261209-109', 'date': '2026-12-09', 'time': '10:00', 'platform': '네이버 쇼핑라이브',
        'title': '[스파오키즈] 이랜드위크🧣 푸퍼부터 기모까지 겨울 준비 끝',
        'tag': '📢라이브 단독 혜택',
        'note': '[N배송] 스파오키즈 인기 기모 데님 모음 49,900→47,400원(5%) · 배송비 2,500원',
        'url': 'https://shoppinglive.naver.com/livebridge/2096171',
        'image': 'https://g-selected.pstatic.net/MjAyNjEyMDdfNDAg/MDAxNzk2NjA1ODY1NjM0.JX7wLY7vDRV9Of3mQzbm9DIEuYmHps2UTTw8bWUlPRAg.3P3CoV8dFVSwTrOjq4kNSatCecuZdhQvzAB8naHcMIog.JPEG/image.jpg?type=w600_q90',
    },
    {
        'id': 'lv-20261209-110', 'date': '2026-12-09', 'time': '15:00', 'platform': '네이버 쇼핑라이브',
        'title': '[스파오키즈] 이랜드위크 마지막 LIVE💛 베스트 겨울 필수템 모아보기',
        'tag': '📢라이브 단독 혜택',
        'note': '[N배송] 스파오키즈 인기 기모 긴팔티 모음 29,900→28,900원(3%) · 무료배송',
        'url': 'https://shoppinglive.naver.com/livebridge/2096172',
        'image': 'https://g-selected.pstatic.net/MjAyNjEyMDdfMTYy/MDAxNzk2NjA1OTQ0MTkx.6FG-LNxlFUGTDPfwd3-fMi_zWvX6ZFDmb5DgFd0AUjUg.xFa2Z6Ba8JeX6R2PQMJUyaLdTCd5-4fja5EgJ6tJrs8g.JPEG/image.jpg?type=w600_q90',
    },
    {
        'id': 'lv-20261209-111', 'date': '2026-12-09', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
        'title': '✨풀무원 토이쿠키 크리스마스 에디션✨',
        'tag': '',
        'note': '풀무원 토이쿠키 크리스마스에디션 140g 4개 27,920→23,920원(14%) · 무료배송',
        'url': 'https://shoppinglive.naver.com/livebridge/2093934',
        'image': 'https://g-selected.pstatic.net/MjAyNjEyMDdfMTk4/MDAxNzk2NjI2MzQwODgz.vvY8RkkQ2X3ZJSFxomirQ7GmA_mfNavCbuO3bq1WVbYg.wzHqAlr_wOXnl2H8BrQxefWEmAZG1xbmyVlqeaMDejgg.JPEG/image.jpg?type=w600_q90',
    },
    {
        'id': 'lv-20261210-17', 'date': '2026-12-10', 'time': '10:00', 'platform': '네이버 쇼핑라이브',
        'title': '하기스🏆2026골든어워즈 브랜드데이🎁선착순 트리플할인➕16%적립까지',
        'tag': '🏆10시 선착순! 7%할인쿠폰',
        'note': '하기스 2027 NEW 네이처메이드 밤부 기저귀 3박스 316,800→261,000원(17%) · 무료배송',
        'url': 'https://shoppinglive.naver.com/livebridge/2089551',
        'image': 'https://g-selected.pstatic.net/MjAyNjEyMDdfMTYx/MDAxNzk2NjEyMjEzNTI0.D11LabhIIAIUQveRy07q1SNAHOThcp2MqHZfTZQtJjQg.-P4oqOZxguAESjdGqRKjtQkuSW11TixmpRnI4NaMltIg.JPEG/image.jpg?type=w600_q90',
    },
    {
        'id': 'lv-20261210-18', 'date': '2026-12-10', 'time': '10:00', 'platform': '네이버 쇼핑라이브',
        'title': '코코하니 26FW 신상 라이브',
        'tag': '소통왕 이벤트🎁',
        'note': '[5+1/교차가능] 모달골지 하니곰 긴팔 실내복 12,900원 · 배송비 2,500원',
        'url': 'https://shoppinglive.naver.com/livebridge/2123824',
        'image': 'https://g-selected.pstatic.net/MjAyNjEyMDdfMjE0/MDAxNzk2NjMzMDEwMTc5.48gTfCkhToOu_npabNAXJhuHR3idkSWnvy8doGH7MC8g.1-XcYo2CDNhuQelqXHvA19mYCQNW0khUXxH0PdIi1Twg.PNG/image.png?type=w600_q90',
    },
    {
        'id': 'lv-20261214-12', 'date': '2026-12-14', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
        'title': '알집 라이브💜',
        'tag': '',
        'note': '[NEW] 알집 캐치 티니핑 소파 274,000→191,800원(30%) · 무료배송',
        'url': 'https://shoppinglive.naver.com/livebridge/2102845',
        'image': 'https://g-selected.pstatic.net/MjAyNjExMzBfMjUw/MDAxNzk1OTk5NDQ2ODcw.jjSC8AFu2aAdGaxfnQxF9SbnX1J96COrqkE-Fnb1MEQg.b9QGru7_6yZRXlh55a5hKympsC_k0--3yQWuMBDLAYwg.JPEG/image.jpg?type=w600_q90',
    },
]
existing_ids = {l['id'] for l in d['lives']}
for nl in new_lives:
    if nl['id'] in existing_ids:
        raise SystemExit('duplicate live id: ' + nl['id'])
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

d['updatedAt'] = '2026-12-08T12:11:00+09:00'

json.dump(d, open('deals.json', 'w'), ensure_ascii=False, indent=1)

# ---- 검증 ----
d2 = json.load(open('deals.json'))
ids = [x['id'] for x in d2['deals']]
print('deals:', len(ids), 'dup:', len(ids) - len(set(ids)))
print('lives:', len(d2['lives']), 'weekend:', len(d2['weekend']), 'gonggu:', len(d2['gonggu']))
bad = [x['id'] for x in d2['deals'] if x['was'] and x['price'] and round((x['was'] - x['price']) / x['was'] * 100) not in range(x['disc'] - 1, x['disc'] + 2)]
print('disc mismatch:', bad)
ids2 = [l['id'] for l in d2['lives']]
print('live dup:', len(ids2) - len(set(ids2)))
fut = [x['id'] for x in d2['deals'] if x['checked'] > '2026-12-08 12:11']
print('future checked:', fut)
