#!/usr/bin/env python3
# 2026-12-08 13:00 회차: 09:13 구간 22건 + 10:07~10:09 구간 3건 확인 반영 + 라이브 3건 보충
import json, shutil, copy

SRC = 'deals.json'
shutil.copy(SRC, 'work/deals.backup.1300_1208.json')
d = json.load(open(SRC))

NOW = '2026-12-08 13:07'
NOWISO = '2026-12-08T13:07:00+09:00'

verified = {
    # 09:13 구간 (22건) — 전부 가격·품절 변동 없음
    'new-20261202-03', 'new-20261207-1', 'new-20261130-12', 'new-20261129-30',
    'new-20261129-28', 'new-20261201-10', 'new-20261129-20', 'new-20261129-19',
    'new-20261129-12', 'new-20261203-02', 'new-20261129-08', 'new-20261129-06',
    'new-20261129-05', 'new-20261129-02', 'coupang-new-02', 'cm29-10', 'cm29-07',
    'cm29-06', 'cm29-02', 'ggomayongpum-02', 'new-20261202-07', 'ggomaggokka-01',
    # 10:07~10:09 구간 중 오래된 3건
    'new-20261208-3', 'new-20261206-01', 'new-20261205-04',
}

seen = set()
for x in d['deals']:
    if x['id'] in verified:
        x['checked'] = NOW
        seen.add(x['id'])
missing = verified - seen
assert not missing, missing

new_lives = [
    {
        "id": "lv-20261208-120",
        "date": "2026-12-08",
        "time": "14:00",
        "platform": "네이버 쇼핑라이브",
        "title": "❄️겨울 유아내복 최대37%+무배🔥1등 가성비 맛집❄️",
        "tag": "알림받기 쿠폰 증정",
        "note": "BABYBOOM 5+1 아기 내복 순면 양면 실내복 15,900원 → 14,700원(7%) 외 배냇가운·스와들·수면조끼 · 배송 3,000원",
        "url": "https://shoppinglive.naver.com/livebridge/2121761",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDdfMTQg/MDAxNzk2NjE4OTUyMTA3.nrr82mLplfULplKwzLZ1ELIgxvW03AeTHvU-DZReXJsg.koFsqQoFek9ZhkNPLEWk8H96hlbTG8eVyJjiZUGLTqog.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261208-121",
        "date": "2026-12-08",
        "time": "17:00",
        "platform": "네이버 쇼핑라이브",
        "title": "❣️[12월 블루밍] 연말 라방 특가 치즈폭탄 떡볶이 밀키트❣️",
        "tag": "6100 할인, 24시까지",
        "note": "낭만부부 치즈 몽땅 떡볶이 밀키트 500g 2봉 19,000원 → 15,900원(16%), 모짜렐라 치즈 가래떡 2봉 15,900원 · 배송 3,500원",
        "url": "https://shoppinglive.naver.com/livebridge/2084722",
        "image": "https://g-selected.pstatic.net/MjAyNjExMDNfNTcg/MDAxNzkzNjY1MjE1NTc3.MMXdENB47U-OVEZot33yLN6KJpq1l34_9CgnDPfDYssg.zMnTQzziJ737DJZs5jZGOsSIEjr2qoEExX-CRnSTfi8g.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261208-122",
        "date": "2026-12-08",
        "time": "19:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍]70년 전통 맛집의 집들이, 캠핑 간편 밀키트 아롱사태수육전골",
        "tag": "2팩 이상 구매 시 스지 1팩+고기육수 1팩 증정",
        "note": "아리향 [푸짐한 3인분] 아롱사태수육 전골 26,900원 → 25,900원(3%) · 배송 4,000원 · 한정수량 100개",
        "url": "https://shoppinglive.naver.com/livebridge/2098890",
        "image": "https://g-selected.pstatic.net/MjAyNjExMDNfMTIg/MDAxNzkzNjc1Njg3NDgy._CAOcyWy474cELkA6lBpmw6hwklVnx4rQGUwppNfAREg.aCE5eiYmagsVU40ZlXtHgPibhzFcPLOscGqE-mDFX2Yg.PNG/image.png?type=w600_q90",
    },
]

existing_ids = {l['id'] for l in d['lives']}
for l in new_lives:
    assert l['id'] not in existing_ids, l['id']
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

d['updatedAt'] = NOWISO
json.dump(d, open(SRC, 'w'), ensure_ascii=False, indent=1)

print('deals', len(d['deals']), 'lives', len(d['lives']))
print('checked 13시', sum(1 for x in d['deals'] if x.get('checked', '').startswith('2026-12-08 13:')))
ids = [x['id'] for x in d['deals']]
print('dup ids', len(ids) - len(set(ids)))
