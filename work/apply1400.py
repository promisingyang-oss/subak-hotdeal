import json, re, collections

P = 'deals.json'
d = json.load(open(P))

# ---- 1) 25 verified deals ----
checks = [
    ('new-20261203-03', '14:08', '무신사 브라우저: 59,000원·52% → 28,320원·후기 44(4.7)·내일(목) 발송 CJ·최저가 도전 → 유지'),
    ('meokkaebi-05',    '14:08', '오늘의집: 43,800원·54% → 19,900원·무료배송·12/14(월) 이내 99%·리뷰 13(5.0) → 유지'),
    ('meokkaebi-03',    '14:09', '오늘의집: 25,700원·30% → 17,900원·무료배송·내일(목) 이내 → 유지'),
    ('meokkaebi-01',    '14:09', '오늘의집: 41,160원·37% → 25,900원·무료배송·12/11(금) 이내 94%·리뷰 153(5.0) → 유지'),
    ('new-20261205-01', '14:09', '오늘의집: 28,800원·69% → 8,900원 특가·무료배송·12/11(금) 90%·리뷰 11,963(4.8) → 유지'),
    ('new-20261205-03', '14:09', '오늘의집: 29,900원·62% → 11,200원 특가·무료배송·12/11(금) 96%·리뷰 5,512(4.7) → 유지'),
    ('ohou-new-03',     '14:10', '오늘의집: 37,800원·34% → 24,900원·무료배송·12/11(금) 80% → 유지'),
    ('ohou-new-02',     '14:10', '오늘의집: 34,000원·42% → 19,500원·배송 2,500원(2만↑ 무료)·12/14(월) 99% → 유지'),
    ('ohou-new-01',     '14:10', '오늘의집: 174,000원·29% → 123,440원·무료배송·12/11(금) 87% → 유지'),
    ('gmarket-new-01',  '14:10', 'G마켓: 28,180원·40% → 16,630원·배송 3,000원(10만↑ 무료)·상품평 0 → 유지'),
    ('cm29-10',         '14:11', '29CM: 23,800원·할인 표기 없음·배송 2,500원(3만↑ 무료)·리뷰 109 → 유지'),
    ('meokkaebi-02',    '14:11', '오늘의집: 27,900원·30% → 19,390원·무료배송·12/14(월) 92%·리뷰 321(4.8) → 유지'),
    ('new-20261208-6',  '14:11', '오늘의집: 25,900원·42% → 14,900원·무료배송·12/11(금) 90% → 유지'),
    ('new-20261206-01', '14:11', '오늘의집: 49,900원·75% → 12,300원 특가·무료배송·12/14(월) 81%·리뷰 192(4.6) → 유지'),
    ('new-20261205-04', '14:12', 'G마켓: 79,900원·74% → 20,720원·무료배송(한진)·12/11(금) 93%·상품평 4.5(5) → 유지'),
    ('new-20261207-1',  '14:12', '오늘의집: 69,000원·21% → 53,900원·무료배송·12/11(금) 91%·리뷰 926(4.9) → 유지'),
    ('new-20261130-11', '14:12', '오늘의집: 42,900원·32% → 28,900원·무료배송·12/11(금) 이내 → 유지(도착예정일 내일→12/11)'),
    ('new-20261130-12', '14:12', '오늘의집: 76,000원·36% → 47,900원·무료배송·12/11(금) 이내 → 유지'),
    ('new-20261208-5',  '14:12', '오늘의집: 45,900원·43% → 25,900원·무료배송·12/11(금) 94%·리뷰 10(5.0) → 유지'),
    ('new-20261204-02', '14:13', '오늘의집: 15,000원·27% → 10,900원·무료배송·12/11(금) 이내 → 유지'),
    ('new-20261203-07', '14:13', '무신사: 115,000원·52% → 55,200원·후기 6(4.8)·내일(목) 발송 → 유지'),
    ('new-20261201-07', '14:13', '무신사: 21,000원·39% → 12,900원·후기 20(5.0)·내일(목) 발송 → 유지'),
    ('new-20261201-08', '14:13', '무신사: 21,000원·39% → 12,900원·후기 47(4.8)·최저가 도전 → 유지'),
    ('new-20261203-01', '14:13', '오늘의집: 29,900원·54% → 13,500원·무료배송·12/11(금) 92%·리뷰 73(4.7) → 유지'),
    ('new-20261202-08', '14:13', '29CM: 49,800원·49% → 25,420원·배송 3,000원(6만↑ 무료)·리뷰 1 → 유지'),
]

byid = {x['id']: x for x in d['deals']}
missing = [c[0] for c in checks if c[0] not in byid]
assert not missing, missing
for iid, hhmm, note in checks:
    x = byid[iid]
    x['checked'] = f'2026-12-09 {hhmm}'
    x['sourceNote'] = x['sourceNote'] + f" · 2026-12-09 {hhmm} 재확인({note})"

# observed delivery change only
x = byid['new-20261130-11']
x['condition'] = x['condition'].replace('내일(목) 이내 도착', '12/11(금) 이내 도착')

# ---- 2) lives: remove started, add new ----
before = len(d['lives'])
removed = [x for x in d['lives'] if x['id'] in ('lv-20261209-114', 'lv-20261209-115')]
assert len(removed) == 2, len(removed)
d['lives'] = [x for x in d['lives'] if x['id'] not in ('lv-20261209-114', 'lv-20261209-115')]

new_lives = [
    {
        "id": "lv-20261210-84",
        "date": "2026-12-10",
        "time": "10:30",
        "platform": "네이버 쇼핑라이브",
        "title": "[홀리데이+세일] 최대 50% 타임딜 & 최대 7만 원 추가 쿠폰까지!",
        "tag": "라이브 전용 1만원 쿠폰",
        "note": "코코지하우스(코코지) — 코코지 하우스와 정서&언어 기초 세트 222,600원 → 163,200원(26%)·무료배송, 산타가 전하는 이야기 아띠 4종 세트 95,600원 → 76,500원(19%), 아띠 단품 23,900~25,900원·배송 3,500원",
        "url": "https://shoppinglive.naver.com/livebridge/2087305",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDdfMTU3/MDAxNzk2NjI5MTk0MjU1.yVwKOHPWKfw805ZRi7jbi1nDYvGpMiPvoEN8aXrZQxgg.AW4E7KXU2C71Sjj8JOZhXTgcVA0dEzmyYOzJh47Ntlkg.PNG/image.png?type=w600_q90"
    },
    {
        "id": "lv-20261215-116",
        "date": "2026-12-15",
        "time": "10:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍] 12월 크리스마스 기획전! (feat.밀폐용기 신제품)",
        "tag": "라이브 전용 15% 할인쿠폰",
        "note": "창신리빙 — 1+1 스카이락 이유식 큐브 보관 용기 점보 2호 인케이스 8칸 43,800원 → 29,900원(31%)·배송 3,000원, 스카이락 프레시 제올라이트 반찬용기 12개 세트 98,700원 → 39,800원(59%)·무료배송",
        "url": "https://shoppinglive.naver.com/livebridge/2083571",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDlfMjU4/MDAxNzk2Nzg4MjMwNzk5NC.cx8zcYOoN_i-IzOBTo5Hh-JCt_KfG2bqxDT8U6tnBdMg.XuDfCqV1KgQAEcw85pd5lw_GtSdUk-GO7AehnkI92x4g.JPEG/image.jpg?type=w600_q90"
    },
]
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda x: (x['date'], x['time']))

# ---- 3) meta ----
d['updatedAt'] = '2026-12-09T14:15:00+09:00'

# ---- 4) validate ----
ids = [x['id'] for x in d['deals']]
assert len(ids) == len(set(ids)), 'duplicate deal ids'
assert len(d['deals']) >= 100, len(d['deals'])
lids = [x['id'] for x in d['lives']]
assert len(lids) == len(set(lids)), 'dup live ids'
for x in d['deals']:
    assert x['checked'] <= '2026-12-09 14:15', (x['id'], x['checked'])
for x in d['lives']:
    if x['date'] == '2026-12-09':
        assert x['time'] > '14:00', (x['id'], x['time'])

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)

print('deals', len(d['deals']), 'lives', before, '->', len(d['lives']))
print('deals updated', len(checks))
print('dates', collections.Counter(x['date'] for x in d['lives']))
print('12/9 lives', [(x['time'], x['title'][:30]) for x in d['lives'] if x['date'] == '2026-12-09'])
