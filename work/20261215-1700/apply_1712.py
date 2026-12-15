import json, io, copy

P = 'deals.json'
d = json.load(open(P, encoding='utf-8'))

CK = '2026-12-15 17:12'
NOTE = ' · 12/15 17:12 재확인(오늘의집 44,800원·정가 68,000원(34%)·품절 아님·무료배송·제주/도서 5,000원·지금 주문 시 내일 출발·12/17(목) 95%·리뷰 1,220)'

# 1) 순환 27건 checked 갱신 + 재확인 기록
tail = ' · 12/15 17:12 재확인(가격·할인율·판매상태 유지·품절 아님)'
for x in d['deals']:
    if x.get('checked') == '2026-12-15 15:10' and x['id'] != 'new-20261129-30':
        x['checked'] = CK
        if x['id'] == 'new-20261204-01':
            x['condition'] = x['condition'].replace('17:00 결제 시 오늘 출발', '지금 주문 시 내일 출발')
        if x['id'] == 'meokkaebi-03':
            x['condition'] = x['condition'].replace('내일(수) 이내 도착', '12/17(목) 이내 도착')
        if x['id'] == 'new-20261207-1':
            x['condition'] = x['condition'].replace('무료배송 · 1박스(6팩)', '무료배송(제주/도서 3,000원) · 1박스(6팩)')
        x['sourceNote'] = x.get('sourceNote', '') + tail

# 2) 쿠팡 1건(임페리얼드림XO 분유 3단계 2개) 확인 → checked 갱신
for x in d['deals']:
    if x['id'] == 'new-20261208-2':
        x['checked'] = '2026-12-15 17:07'
        x['sourceNote'] = x.get('sourceNote', '') + ' · 12/15 17:07 재확인(쿠팡 상품 페이지 200 열림: 2개 44,000원(1개 22,900원)·쿠폰할인 2,330원 표기·무료배송·소비기한 2027-11-11 이후 유지)'

# 3) 킨도 오슬림 베베가드 밴드 3팩: 43,500 → 44,800 인상 → 같은 카테고리 새 특가로 교체
NEW = {
    "id": "new-20261215-2",
    "name": "bambo 밤보그린 기저귀 2단계 밴드형 30매×6팩 1박스(180매)",
    "brand": "bambo",
    "price": 52900,
    "was": 120000,
    "disc": 55,
    "unitLabel": "1매당",
    "unitValue": 294,
    "unitBase": 180,
    "unitWord": "매",
    "badges": ["무료배송"],
    "condition": "55% 할인 · 무료배송 · 30매×6팩(180매) · 지금 주문 시 내일 출발 · 12/17(목) 이내 도착 · 리뷰 49(4.9)",
    "source": "오늘의집",
    "sourceNote": "2026-12-15 17:10 오늘의집 상품 페이지·기저귀 랭킹(79위) 확인 — 정가 120,000원 → 52,900원(55%)·무료배송·내일 출발·12/17(목) 이내 도착·리뷰 49(평점 4.88)·쿠폰 받으면 48,668원 표시 · 제조 덴마크 ABENA International",
    "checked": CK,
    "url": "https://store.ohou.se/goods/923518",
    "refUrl": "",
    "note": "덴마크 밤보네이처 친환경 기저귀(밴드형 2단계, 3~6kg 신생아용) 180매. 매당 약 294원. 쿠폰 적용 시 48,668원.",
    "ages": ["infant"],
    "cat": "기저귀·물티슈",
    "emoji": "🧷",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-207234059603968.jpg?w=1200",
    "addedAt": "2026-12-15T17:12:00+09:00",
}
for i, x in enumerate(d['deals']):
    if x['id'] == 'new-20261129-30':
        d['deals'][i] = NEW
        break
else:
    raise SystemExit('target deal not found')

# 4) 라이브: 17:00 시작한 방송 5건 제거
drop = {'lv-20261215-302', 'lv-20261215-303', 'lv-20261215-304', 'lv-20261215-305', 'lv-20261215-307'}
before = len(d['lives'])
d['lives'] = [l for l in d['lives'] if l['id'] not in drop]
assert before - len(d['lives']) == 5, (before, len(d['lives']))

# 5) updatedAt
d['updatedAt'] = '2026-12-15T17:14:00+09:00'

# 무결성
ids = [x['id'] for x in d['deals']]
assert len(ids) == len(set(ids)) == 100
lids = [l['id'] for l in d['lives']]
assert len(lids) == len(set(lids))
keys = [(l['date'], l['time'], l['title']) for l in d['lives']]
assert len(keys) == len(set(keys))
fut = [x['checked'] for x in d['deals'] if x['checked'] > '2026-12-15 17:14']
print('deals', len(d['deals']), 'lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('future checked:', fut)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written')
