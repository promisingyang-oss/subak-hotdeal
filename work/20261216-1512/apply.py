#!/usr/bin/env python3
"""2026-12-16 15:12 순환 갱신 — deals.json 적용 스크립트.
- 비쿠팡 13:04 구간 28건 checked 갱신 + 조건 표기 정정(도착일 등)
- 라이브: 시작(14:30) 방송 제거 + 누락 예정 방송 6건 보충 + 일정 변경·이동 반영
"""
import json, re, datetime

ROOT = '/workspace/subak-hotdeal'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
TS = now.strftime('%Y-%m-%d %H:%M')
TS_ISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
HHMM = now.strftime('%H:%M')
print('TS', TS)

D = json.load(open(f'{ROOT}/deals.json', encoding='utf-8'))

# ---------- 1) deals: 13:04 구간 28건 ----------
UPD = {
 'new-20261214-6': ('G마켓 11,130원 쿠폰가·기존가 46,300원(75%)·무료배송(한진)·오늘출발 마감(내일 출발)·12/18(금)까지 도착 89%·품절 아님 → 유지',
                    [('12/17(목)까지 도착 89%', '12/18(금)까지 도착 89%')]),
 'new-20261209-2': ('오늘의집 20,160원(19%, 25,000원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 도착 → 유지',
                    [('12/17(목) 이내 도착', '12/18(금) 이내 도착')]),
 'new-20261208-6': ('오늘의집 18,500원(표기 28%, 25,900원)·무료배송(제주/도서 3,000원)·12/18(금) 이내 90% → 유지',
                    [('12/17(목) 이내 90%', '12/18(금) 이내 90%')]),
 'new-20261208-5': ('오늘의집 25,900원(43%, 45,900원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 94% → 유지',
                    [('12/17(목) 이내 94%', '12/18(금) 이내 94%')]),
 'new-20261208-4': ('무신사 21,330원(47%, 40,000원)·후기 68(4.9)·오늘 22시까지 결제 시 내일(목) 도착보장·결산 빅세일 → 유지', None),
 'new-20261208-1': ('오늘의집 59,800원(27%, 82,000원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 93%·리뷰 464 → 유지', None),
 'new-20261207-1': ('오늘의집 53,900원(21%, 69,000원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 91%·리뷰 931 → 유지', None),
 'new-20261204-01': ('오늘의집 67,500원(24%, 89,700원)·무료배송·17:00까지 결제 시 오늘 출발·12/18(금) 이내 90% → 유지',
                     [('지금 주문 시 내일 출발', '17:00까지 결제 시 오늘 출발')]),
 'new-20261203-07': ('무신사 63,000원(45%, 115,000원)·결산 빅세일·후기 7(4.9)·키즈 세트 의류 1위 → 유지',
                     [('후기 6(4.8)', '후기 7(4.9)')]),
 'new-20261203-01': ('오늘의집 13,500원(54%, 29,900원)·무료배송·12/18(금) 이내 93% → 유지', None),
 'new-20261201-07': ('무신사 12,900원(39%, 21,000원)·후기 20(5.0) → 유지', None),
 'new-20261201-08': ('무신사 12,900원(39%, 21,000원)·후기 47(4.8) → 유지', None),
 'new-20261130-11': ('오늘의집 28,900원(32%, 42,900원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 도착 → 유지',
                     [('12/17(목) 이내 도착', '12/18(금) 이내 도착')]),
 'new-20261129-37': ('카카오톡딜 28,500원~(13%, 33,000원)·무료배송·리뷰 28 → 유지', None),
 'new-20261215-2': ('오늘의집 52,900원(55%, 120,000원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 도착·리뷰 49 → 유지', None),
 'new-20261129-29': ('오늘의집 11,900원(40%, 19,900원)·무료배송·12/18(금) 이내 84%·리뷰 1,706 → 유지',
                     [('리뷰 1,703', '리뷰 1,706')]),
 'new-20261129-25': ('무신사 120,340원(50%, 239,000원)·최저가 도전 → 유지', None),
 'new-20261129-19': ('오늘의집 24,900원(49%, 49,000원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 95%·리뷰 93 → 유지', None),
 'new-20261129-18': ('오늘의집 82,000원(24%, 109,000원)·특가·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 93%·리뷰 5,148 → 유지', None),
 'ohou-new-10': ('오늘의집 13,230원(44%, 23,900원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 93%·리뷰 589 → 유지', None),
 'ohou-new-09': ('오늘의집 17,000원(39%, 28,000원)·배송비 3,000원(70,000원 이상 무료)·지금 주문 시 내일 출발·12/18(금) 이내 88% → 유지', None),
 'ohou-new-06': ('오늘의집 11,800원(7%, 12,800원)·무료배송·12/21(월) 이내 99% → 유지', None),
 'cm29-07': ('29CM 42,900원(16%, 50,900원)·조건부 무료배송(7만원 이상, 제주/도서 3,000원 추가)·예약배송 12/23 이내 배송 시작·리뷰 16 → 유지',
             [('리뷰 15', '리뷰 16')]),
 'cm29-06': ('29CM 19,800원(17%, 23,900원)·배송 3,000원(7만원 이상 무료)·예약배송 12/23 이내 배송 시작·리뷰 228 → 유지',
             [('리뷰 226', '리뷰 228')]),
 'cm29-02': ('29CM 26,900원(18%, 32,900원)·조건부 무료배송(7만원 이상)·예약배송 12/18 이내 배송 시작·리뷰 20 → 유지', None),
 'meokkaebi-06': ('오늘의집 17,900원(19%, 22,200원)·무료배송·지금 주문 시 내일 출발·12/18(금) 이내 도착 → 유지', None),
 'meokkaebi-05': ('오늘의집 19,900원(54%, 43,800원)·무료배송·12/21(월) 이내 99%·리뷰 13 → 유지', None),
 'meokkaebi-03': ('오늘의집 17,900원(30%, 25,700원)·무료배송·내일(목) 이내 도착 → 유지', None),
}

hit = 0
for x in D['deals']:
    if x['id'] in UPD and x['checked'] == '2026-12-16 13:04':
        txt, reps = UPD[x['id']]
        x['sourceNote'] = x['sourceNote'] + f' · 12/16 {HHMM} 재확인({txt})'
        x['checked'] = TS
        if reps:
            for a, b in reps:
                if a in x['condition']:
                    x['condition'] = x['condition'].replace(a, b)
                else:
                    print('COND MISS', x['id'], repr(a))
        hit += 1
print('deals checked updated:', hit, '/', len(UPD))
assert hit == len(UPD)

# ---------- 2) lives ----------
NV = json.load(open(f'{ROOT}/work/20261216-1504/live/nv_timeline_full.json', encoding='utf-8'))
OG = {
 2124867: 'https://g-selected.pstatic.net/MjAyNjEyMDhfMjEy/MDAxNzk2NzE3ODgxMzg0.Pdc4ARW9Bcu5-Z8nN-bunsKR1xRhfcdclnVkV3ydBewg.cAB66kaMELs2D9HIwMbHcVyjgfd5XWyiSSaWkax8sKkg.JPEG/image.jpg?type=w600_q90',
 2127473: 'https://g-selected.pstatic.net/MjAyNjEyMTBfMTUz/MDAxNzk2ODg4OTAyNzEy.0LEKjFnhCUvNwR3fQtXjMjLfoGyhM0V9uj44eW--Suog.lgZCwL8YP-bWKfumED99Gw9QaSH55SeJdUpk4KuN_sYg.PNG/image.png?type=w600_q90',
 2121789: 'https://g-selected.pstatic.net/MjAyNjEyMTVfMTEy/MDAxNzk3MzAxNjgxNzYw.l_3RG_FzUeCcS3FUDZIdBPA3PqXr6sVmNajOzx7gbNMg.ivLa3moyyEtAksS-4EXpCeofKVqcqYc1QH_FY8DnHcIg.PNG/image.png?type=w600_q90',
 2101062: 'https://g-selected.pstatic.net/MjAyNjEyMTBfMTQg/MDAxNzk2ODkwNzY0OTI3.C-XuUkHobrQtrtGj7y_t8rl0rsiTWr1Hi-kUI7W5qjAg.87XPIW4GUTzpA_vSTrpJzWHbWU1Wkn-r9jpNU7EDraQg.JPEG/image.jpg?type=w600_q90',
 2127020: 'https://g-selected.pstatic.net/MjAyNjEyMTBfMTgw/MDAxNzk2ODcxMjc3MzYy.OJTJ8nZ4gSqIjF0B9Niw_zVEk9RMirvsqDqmLFE1qMYg.gj5TOt6n4tKhmd8Zah_SO6Spb9vjfzH9pLnsjvMoLVcg.PNG/image.png?type=w600_q90',
 2060545: 'https://g-selected.pstatic.net/MjAyNjEyMTVfNTkg/MDAxNzk3MzA3NTk1ODg2.0UEWBj45rQHKJIh6xMDHOdBW69ECGWYb4xkCcK-bdN0g.ZLS4N7hV2b1GFschyEE1Oz7-0oR0uEP1c8vfbso8_lUg.PNG/image.png?type=w600_q90',
}
NV_ADD = [2124867, 2127473, 2121789, 2101062, 2127020, 2060545]

nv_index = {}
for key, lst in NV.items():
    for it in lst:
        nv_index[it['broadcast']['id']] = it

def clean(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()

def mk_nv(i):
    it = nv_index[i]
    b = it['broadcast']; owner = (it.get('owner') or {}).get('name') or ''
    prods = it.get('shoppingProducts') or []
    prod = next((p for p in prods if p.get('represent')), prods[0] if prods else None)
    title = clean(b['title'])
    benefits = [clean(x.get('message')) for x in (it.get('benefits') or []) if x.get('message')]
    tag = benefits[0] if benefits else (clean(b.get('description')) or owner)
    note_parts = []
    if prod:
        pname = clean(prod.get('name', ''))
        price = prod.get('price'); sale = prod.get('salePrice'); dr = prod.get('discountRate') or 0
        brand = clean(prod.get('brandName') or owner)
        note_parts.append(brand if brand else owner)
        if dr and sale and sale > price:
            note_parts.append(f'{pname} {sale:,}원 → {price:,}원({dr}%)')
        else:
            note_parts.append(f'{pname} {price:,}원')
        if prod.get('freeDelivery'):
            note_parts.append('무료배송')
        elif prod.get('deliveryFee'):
            note_parts.append(f"배송비 {prod['deliveryFee']:,}원")
        if owner and owner != brand:
            note_parts.append(owner)
    else:
        note_parts = [owner] if owner else []
    note = ' · '.join([p for p in note_parts if p])
    dt = b['expectedStartDate'][:10]; tm = b['expectedStartDate'][11:16]
    return {'id': f'lv-{dt.replace("-","")}-{i}', 'date': dt, 'time': tm,
            'platform': '네이버 쇼핑라이브', 'title': title, 'tag': tag, 'note': note,
            'url': f'https://shoppinglive.naver.com/livebridge/{i}', 'image': OG.get(i, '')}

new_nv = [mk_nv(i) for i in NV_ADD]
# no-product 방송은 페이지에서 확인한 혜택 문구로 note 보완
FIX = {
 'lv-20261217-2127473': '컬리N마트 · 포노부오노 라이브 특가(최대 30% 할인) · 4만원 이상 구매 시 올리브 화덕 브레드 170g 본품 증정(한정수량) · 증정 이벤트/구매왕 이벤트',
 'lv-20261221-2121789': '에센티아팩토리 · 200g+200g 에티오피아 아바야 게이샤 외 14종 원두 g1 예가체프 커피 33,400원 → 24,000원(28%) · 무료배송 · 구매왕/구매인증/퀴즈 이벤트',
 'lv-20261221-2127020': '컬리N마트 · [컬리x프릳츠] 스페셜티 커피 라이브특가(최대 40%+증정) · 증정 이벤트(선착순 한정)/구매 인증 이벤트',
}
for e in new_nv:
    if e['id'] in FIX: e['note'] = FIX[e['id']]

# 기존 라이브 수정/제거
REMOVE = {'lv-20261216-63050', 'lv-20261222-1', 'lv-20261222-1200', 'lv-20261218-1100'}
lives = []
for x in D['lives']:
    if x['id'] in REMOVE: continue
    if x['id'] == 'lv-20261216-10':
        x['time'] = '19:00'
    if x['id'] == 'lv-20261222-1000b':
        x['id'] = 'lv-20261221-2132548'
        x['date'] = '2026-12-21'; x['time'] = '19:00'
        x['title'] = '[탑텐키즈] 12/21 브랜드데이 라이브 앵콜 특가!'
        x['note'] = x['note'] + ' · 12/16 15:12 일정 변경 확인(12/22 10:00 → 12/21 19:00)'
    lives.append(x)

before = len(D['lives'])
all_dates = sorted({x['date'] for x in lives} | {x['date'] for x in new_nv})
newlives = []
for dt in all_dates:
    g = [x for x in lives if x['date'] == dt]
    nv = [x for x in g if '네이버' in x['platform']] + [x for x in new_nv if x['date'] == dt]
    kk = [x for x in g if '카카오' in x['platform']]
    nv.sort(key=lambda x: x['time']); kk.sort(key=lambda x: x['time'])
    newlives += nv + kk
ids = [x['id'] for x in newlives]
assert len(ids) == len(set(ids)), 'dup ids'

D['lives'] = newlives
D['updatedAt'] = TS_ISO
json.dump(D, open(f'{ROOT}/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

from collections import Counter
print('lives', before, '->', len(newlives), '(+%d)' % len(new_nv))
print(Counter(x['date'] for x in newlives))
for x in new_nv: print(' NEW', json.dumps(x, ensure_ascii=False))
