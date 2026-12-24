# -*- coding: utf-8 -*-
import json, datetime, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-0900'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 9, 14, tzinfo=KST):
    sys.exit('too early: new-20261221-1 reaches 72h at 09:14')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0900_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


# ---------- 1) targets: checked 2026-12-24 00:09 group, 24 items (23 오늘의집 + 1 G마켓) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 24, len(sel)
assert all(x['checked'] == '2026-12-24 00:09' for x in sel)
oldest = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 00:09']
assert len(oldest) == 24 and set(oldest) == tset

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261221-1'], overdue

REPLACED_ID = 'new-20261221-1'

# ---------- 2) verify the 23 kept targets ----------
kept = []
for x in sel:
    i = x['id']
    if i == REPLACED_ID:
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
        assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
        assert int(v['price']) == x['price'], (i, v['price'], x['price'])
        assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    else:
        assert x['source'] == 'G마켓' and i == 'new-20261221-2', (i, x['source'])
    kept.append(i)

assert len(kept) == 23
print('kept verified:', len(kept))

# ---------- 3) update sourceNote + checked for kept targets ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        txt = '12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ','))
    else:
        txt = '12/24 %s 재확인(web_fetch 직접 확인 · %s원 쿠폰가·기존가 %s원(%s%%) 유지 · 무료배송 한진택배 · 12/28(월) 출발 예정 · 12/29(화)까지 도착 확률 89%% · 제주 3,000원/도서산간 5,000원 · 품절 표기 없음) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) replace overdue new-20261221-1 with new-20261224-1 (오늘의집 3657601) ----------
old_deal = next(x for x in d['deals'] if x['id'] == REPLACED_ID)
assert old_deal['cat'] == '키즈' and old_deal['source'] == '오늘의집'
new_deal = {
    "id": "new-20261224-1",
    "name": "아동 화장실 욕실화 키즈 주니어 발등 낮은 미끄럼방지 욕실 슬리퍼",
    "brand": "페이퍼플레인키즈",
    "price": 9900,
    "was": 18900,
    "disc": 47,
    "unitLabel": "",
    "unitValue": None,
    "unitBase": None,
    "unitWord": "",
    "badges": ["무료배송"],
    "condition": "18,900 → 9,900원(47%) · 무료배송(제주/도서산간 3,000원) · S(160-180)/M(190-200)/L(210-230) 3사이즈·6컬러 · 평일 16:30까지 결제 시 오늘출발 · 12/29(화) 이내 도착 예정 94% · 리뷰 177(4.9)",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 09:15 오늘의집 상품 페이지 확인 · 정가 18,900원 → 9,900원(47%%) · 페이퍼플레인키즈 아동 화장실 욕실화 키즈 주니어(160-230mm S·M·L 3사이즈·딥그레이/딥그린/베이지/옐로우/핑크/화이트 6컬러·발등 낮은 설계) · 무료배송(제주도/도서산간 3,000원) · 평일 16:30까지 결제 시 오늘출발·12/29(화) 이내 도착 예정 94% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 4.9·리뷰 177 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 09:14)한 누볼라 23g 초경량 호텔 키즈 욕실화 슬리퍼(new-20261221-1)를 내려 같은 키즈 카테고리 새 특가로 대체 등록",
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/3657601",
    "refUrl": "",
    "note": "페이퍼플레인키즈 아동 욕실화 슬리퍼(160~230mm 3사이즈, 6컬러). 47% 할인 9,900원, 리뷰 177(4.9).",
    "ages": ["toddler", "kids"],
    "cat": "키즈",
    "emoji": "🥿",
    "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/20657910/1754275266550.jpg?w=1200",
    "addedAt": STAMP,
}
assert abs(round((1 - new_deal['price'] / new_deal['was']) * 100) - new_deal['disc']) <= 1
assert new_deal['id'] not in {x['id'] for x in d['deals']}
assert new_deal['url'] not in {x['url'] for x in d['deals']}
assert new_deal['name'] not in {x['name'] for x in d['deals']}
idx = next(k for k, x in enumerate(d['deals']) if x['id'] == REPLACED_ID)
d['deals'][idx] = new_deal
print('replaced', REPLACED_ID, '->', new_deal['id'])

# ---------- 5) lives: remove started (<= NOW), add new kakao 63339 ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 2 and {l['id'] for l in past} == {'lv-20261224-62851', 'lv-20261224-62948'}, [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

new_live = {
    "id": "lv-20261228-63339",
    "date": "2026-12-28",
    "time": "17:00",
    "platform": "카카오 쇼핑라이브",
    "title": "2026년 마지막 톡딜 역대급 혜택!!",
    "tag": "톡딜 32% 할인 + 구매인증 사은품",
    "note": "낭만부부 · 낭만부부 치즈몽땅 떡볶이 밀키트 500g×2봉 19,000원(톡딜 2봉 12,900원·32%%) · 무료배송 (12/24 %s 카카오 캘린더 12/28 식품 탭 신규 오픈 확인)" % CHECKED[11:],
    "url": "https://shoppinglive.kakao.com/live/63339",
    "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261224085500_9fc43b9820e54d7980e5ad6a89956973.jpg?type=thumb&opt=R1080x1080",
}
assert new_live['id'] not in {l['id'] for l in d['lives']}
assert new_live['url'] not in {l['url'] for l in d['lives']}
d['lives'].append(new_live)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

d['updatedAt'] = STAMP

# ---------- 6) validations ----------
deals = d['deals']
assert len(deals) == 100, len(deals)
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert len({x['name'] for x in deals}) == 100
assert all(x.get('image') for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
for x in deals:
    if x['was'] and x.get('disc') is not None:
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, x['id']
for x in deals:
    assert datetime.datetime.fromisoformat(x['addedAt']) > NOW - datetime.timedelta(hours=72), x['id']
for k in ['note', 'weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
# untouched deals identical
for old in backup['deals']:
    if old['id'] in tset:
        continue
    cur = next(x for x in deals if x['id'] == old['id'])
    assert cur == old, old['id']
# kept targets: only sourceNote/checked changed
for old in backup['deals']:
    if old['id'] in set(kept):
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
# lives
old_lives = {l['id']: l for l in backup['lives']}
cur_lives = {l['id']: l for l in d['lives']}
assert set(cur_lives) == (set(old_lives) - {'lv-20261224-62851', 'lv-20261224-62948'}) | {new_live['id']}
for lid, l in old_lives.items():
    if lid not in cur_lives:
        continue
    assert cur_lives[lid] == l, lid
assert cur_lives[new_live['id']] == new_live
assert len({x['id'] for x in d['lives']}) == len(d['lives'])
assert len({x['url'] for x in d['lives']}) == len(d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys)

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied deals', len(deals), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'], 'checked', CHECKED)
print('checked dist:', collections.Counter(x['checked'] for x in deals))
print('cats:', collections.Counter(x['cat'] for x in deals))
print('sources:', collections.Counter(x['source'] for x in deals))
print('live platforms:', collections.Counter(x['platform'] for x in d['lives']))
print('lives by date:', dict(sorted(collections.Counter(l['date'] for l in d['lives']).items())))
print('next live:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in d['lives'][:3]])
json.dump({'checked': CHECKED, 'stamp': STAMP, 'kept': kept, 'removed_lives': [l['id'] for l in past], 'added_lives': [new_live['id']], 'replaced': {REPLACED_ID: new_deal['id']}},
          open(W + '/apply_meta.json', 'w'), ensure_ascii=False, indent=1)
