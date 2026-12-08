#!/usr/bin/env python3
# 2026-12-08 09:00 회차: checked 2026-12-08 00:04~00:09 구간 25건 확인 반영, 라이브 1건 제거 + 2건 보충
import json, datetime

KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST).replace(second=0, microsecond=0)
stamp = now.strftime('%Y-%m-%d %H:%M')
iso = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

path = 'deals.json'
d = json.load(open(path))

checked_ids = [
    'new-20261208-1', 'new-20261204-01', 'new-20261202-08', 'new-20261202-03', 'new-20261207-1',
    'new-20261130-12', 'new-20261129-30', 'new-20261129-28', 'new-20261201-10', 'new-20261129-20',
    'new-20261129-19', 'new-20261129-12', 'new-20261203-02', 'new-20261129-08', 'new-20261129-06',
    'new-20261129-05', 'new-20261129-02', 'coupang-new-02', 'cm29-10', 'cm29-07', 'cm29-06',
    'cm29-02', 'ggomayongpum-02', 'new-20261202-07', 'ggomaggokka-01',
]

# 확인 중 실제로 읽은 표기 갱신(배송일·후기 수)
note_fix = {
    'new-20261130-12': "12:00까지 결제 시 오늘 출발, 내일(수) 12/9 이내 도착 예정",
    'new-20261129-30': "12:00까지 결제 시 오늘 출발, 12/10(목) 이내 도착 95%",
    'new-20261129-28': "리뷰 9,671개, 10:00까지 결제 시 오늘 출발, 12/10(목) 92%",
    'new-20261129-20': "12:00까지 결제 시 오늘 출발, 12/10(목) 88%",
    'new-20261129-19': "12/10(목) 이내 도착 93%, 14:00까지 결제 시 오늘 출발",
    'new-20261129-06': "리뷰 35개, 12:00까지 결제 시 오늘 출발, 12/10(목) 99%",
    'new-20261129-05': "12:00까지 결제 시 오늘 출발, 내일(수) 12/9 이내 도착",
    'new-20261129-02': "리뷰 4,819개, 주문제작, 12/10(목) 86%",
    'ggomayongpum-02': "상품평 9,634개, 내일(수) 12/9 도착",
    'new-20261129-08': "상품평 1,993개, 내일(수) 12/9 도착",
    'new-20261202-07': "상품평 642개, 내일(수) 12/9 도착, 타임딜 진행 중",
    'new-20261129-12': "12/11(금) 출발 예정 · 12/12(토) 도착 80%(CJ택배, 무료배송)",
    'new-20261202-03': "상품평 364개, 내일(수) 12/9 도착",
}
note_replace = {
    'new-20261130-12': ("지금 주문 시 12/7(월) 출발, 12/8(화) 이내 도착 예정.", note_fix['new-20261130-12'] + "."),
    'new-20261129-19': ("12/7(월) 출발, 12/9(수) 이내 도착 90%.", note_fix['new-20261129-19'] + "."),
    'new-20261129-06': ("리뷰 35개 · 12/9(수) 이내 도착 99%.", "리뷰 35개 · 12/10(목) 이내 도착 99%."),
    'new-20261129-05': ("12/8(화) 이내 도착 예정, 무이자 할부 가능.", "12/9(수) 이내 도착 예정, 무이자 할부 가능."),
    'new-20261129-02': ("리뷰 4,763개. 매당 약 30원.", "리뷰 4,819개. 매당 약 30원."),
    'new-20261129-02b': ("12/8(화) 이내 도착 86%.", "12/10(목) 이내 도착 86%."),
    'new-20261129-12': ("12/10(목) 출발 예정.", "12/11(금) 출발 예정."),
    'ggomayongpum-02': ("상품평 9,576개.", "상품평 9,634개."),
    'new-20261129-08': ("상품평 1,960", "상품평 1,993"),
    'new-20261202-07': ("상품평 632", "상품평 642"),
    'new-20261202-03': ("상품평 361", "상품평 364"),
}

byid = {x['id']: x for x in d['deals']}
missing = [i for i in checked_ids if i not in byid]
assert not missing, missing

for i in checked_ids:
    byid[i]['checked'] = stamp

for k, (old, new) in note_replace.items():
    if k == 'new-20261129-02b':
        x = byid['new-20261129-02']
    else:
        x = byid[k]
    if old in x['note']:
        x['note'] = x['note'].replace(old, new)
    else:
        print('note miss:', k, old)

# 라이브: 이미 시작한 09:00 한우 방송 제거
before = len(d['lives'])
d['lives'] = [x for x in d['lives'] if x['id'] != 'lv-20261208-100']
print('lives removed:', before - len(d['lives']))

new_lives = [
    {
        "id": "lv-20261214-8",
        "date": "2026-12-14",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍] ⚡홀리데이+세일⚡ 유산균 역대급 특가+증정 LIVE🔥",
        "tag": "홀리데이+세일 · 사은품 증정",
        "note": "바이오메라 프로바이오틱스 키즈 아기 어린이 유산균 우유맛 100억 30포×5개 310,000원 → 186,000원(40%) · 무료배송",
        "url": "https://shoppinglive.naver.com/livebridge/2089404",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDJfODkg/MDAxNzk2MTg5MjAzNjI4.OZqVnV5fdePds1CgEK4x591JTPUMaY6I3Tjyh-JpZugg.IVTwjv5dhkFHohc1y0t3QEP3ZCLLruIWKXaIjL_DHnUg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261214-9",
        "date": "2026-12-14",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍]청정원 12/14 홀리데이 라이브",
        "tag": "홀리데이 특가",
        "note": "청정원 스파게티소스 로제 600g 외 6종 총 4개 + 면 250g 증정 39,580원 → 16,640원(57%) · 무료배송",
        "url": "https://shoppinglive.naver.com/livebridge/2102140",
        "image": "https://g-selected.pstatic.net/MjAyNjExMTZfMTYx/MDAxNzk0ODIwNTM2MzMz.yeuo_YIt-51LmXIXEPA5YgbwjU3738fCR1_FFWNjrXQg.odMTdmCe6NvyPcXlXXf1W8cof5RJcavJe7hWv2VE1Vgg.PNG/image.png?type=w600_q90",
    },
]
for nl in new_lives:
    idx = next((n for n, x in enumerate(d['lives'])
                if (x['date'], x['time']) > (nl['date'], nl['time'])), len(d['lives']))
    d['lives'].insert(idx, nl)
print('lives total:', len(d['lives']))

d['updatedAt'] = iso

# 검증
ids = [x['id'] for x in d['deals']]
assert len(ids) == len(set(ids)), 'deal id dup'
lids = [x['id'] for x in d['lives']]
assert len(lids) == len(set(lids)), 'live id dup'
assert len(d['deals']) >= 100
past = [x for x in d['lives'] if (x['date'], x['time']) < ('2026-12-08', stamp[11:])]
print('deals:', len(d['deals']), 'dup:', len(ids) - len(set(ids)))
print('past lives left:', [(x['date'], x['time'], x['title'][:20]) for x in past])
print('stamp:', stamp, 'iso:', iso)

json.dump(d, open(path, 'w'), ensure_ascii=False, indent=1)
print('written')
