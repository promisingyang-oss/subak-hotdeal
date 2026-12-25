# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261225-1500'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if not (datetime.datetime(2026, 12, 25, 15, 0, tzinfo=KST) <= NOW < datetime.datetime(2026, 12, 25, 16, 0, tzinfo=KST)):
    sys.exit('outside 15:xx window')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1500_1225.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: checked 2026-12-25 11:13 group (23) ----------
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-25 11:13']
assert len(group) == 23, len(group)
assert targets == group, set(targets) ^ set(group)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 23, len(sel)
assert all(x['checked'] == '2026-12-25 11:13' for x in sel)
src_cnt = collections.Counter(x['source'] for x in sel)
print('sources of targets:', dict(src_cnt))
assert dict(src_cnt) == {'오늘의집': 23}, src_cnt

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261222-3'], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 12 * 3600]
print('next due <=12h:', soon)

REPLACE = {'new-20261222-3': 'new-20261225-3'}

# ---------- 3) verify 23 targets ----------
kept = []
for x in sel:
    i = x['id']
    v = oh[i]
    assert v['status'] == 200, (i, v.get('status'))
    assert int(v['price']) == x['price'], (i, v['price'], x['price'])
    assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
    assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
    assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
    rev = int(v['rev'])
    if i in REPLACE:
        print('target to replace (72h):', i, x['name'], x['price'], 'verified live', v['price'], v['reg'], 'rev', rev)
        continue
    txt = ('12/25 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(rev, ',')))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED
    kept.append(i)
assert len(kept) == 22
print('kept verified:', len(kept))

# ---------- 4) replacement deal (키즈) ----------
old = next(x for x in sel if x['id'] == 'new-20261222-3')
new_deal = {
    "id": "new-20261225-3",
    "name": "아동용 뽀송 프리미엄 40수 목욕 샤워 가운",
    "brand": "올리빙",
    "price": 12900,
    "was": 35800,
    "disc": 63,
    "unitLabel": "",
    "unitValue": None,
    "unitBase": None,
    "unitWord": "",
    "badges": ["무료배송"],
    "condition": ("35,800 → 12,900원(63%) · 무료배송(제주/도서산간 6,000원) · 지금 주문 시 12/28(월) 출발 · "
                  "12/30(수) 이내 도착 예정 93% · 아동용 그레이/성인용 핑크 2옵션 · 리뷰 377(4.7) · 구매 TOP 50 바스타월·가운·기타 순위"),
    "source": "오늘의집",
    "sourceNote": (f"{CHECKED} 오늘의집 상품 페이지 확인 · 정가 35,800원 → 12,900원(63%) · 아동용 뽀송 프리미엄 40수 목욕 샤워 가운"
                   "(품명 뽀송 샤워 목욕 호텔 가운 모음전·옵션 아동용 그레이/성인용 핑크·제조국 베트남·제조자 올리빙) · "
                   "무료배송(제주도/도서산간 6,000원) · 지금 주문 시 12/28(월) 출발·12/30(수) 이내 도착 예정 93% · "
                   "13P 적립(WELCOME 0.1%) · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · "
                   "평점 4.7·리뷰 377·스타일링샷 197·스크랩 4,296·문의 25 · 구매 TOP 50 바스타월·가운·기타 순위 · "
                   "이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-22 15:06)한 "
                   "스탠다드 뉴욕 키즈 긴팔 잠옷 세트 어린이 파자마 아동 홈웨어 3Color(new-20261222-3, 23,900원)를 내려 "
                   "같은 키즈 카테고리 새 특가로 대체 등록"),
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/207664",
    "refUrl": "",
    "note": "올리빙 아동용 뽀송 프리미엄 40수 목욕 샤워 가운(아동용 그레이/성인용 핑크 2옵션). 63% 할인 12,900원, 무료배송, 리뷰 377(4.7), 구매 TOP 50.",
    "ages": ["toddler", "kids"],
    "cat": "키즈",
    "emoji": "🛁",
    "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/169949644937136155.jpg?w=1200",
    "addedAt": STAMP,
}
# insert at the old item's position
oi = next(k for k, x in enumerate(d['deals']) if x['id'] == 'new-20261222-3')
assert d['deals'][oi]['cat'] == new_deal['cat'] == '키즈'
d['deals'][oi] = new_deal

# ---------- 5) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
assert past == [], [l['id'] for l in past]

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
assert list(d.keys()) == list(backup.keys())

for oldx in backup['deals']:
    oid = oldx['id']
    if oid == 'new-20261222-3':
        assert not any(x['id'] == oid for x in deals), oid
        assert new_deal in deals
        continue
    cur = next(x for x in deals if x['id'] == oid)
    if oid in tset:
        a = dict(oldx); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, oid
        assert cur['checked'] == CHECKED, oid
        assert cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('→ 유지'), oid
        assert cur['sourceNote'].count(' · ') == oldx['sourceNote'].count(' · ') + 1, oid
    else:
        assert cur == oldx, oid

assert d['lives'] == backup['lives']
assert len(d['lives']) == 62
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

c = collections.Counter(x['checked'] for x in deals)
print('checked dist:', dict(sorted(c.items())))
print('sources:', dict(collections.Counter(x['source'] for x in deals)))
print('cats:', dict(collections.Counter(x['cat'] for x in deals)))
ld = collections.Counter(l['date'] for l in d['lives'])
print('live dates:', dict(sorted(ld.items())))
print('live platforms:', dict(collections.Counter(l['platform'] for l in d['lives'])))

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({
    'checked': CHECKED, 'stamp': STAMP, 'kept': kept,
    'replaced': {'new-20261222-3': 'new-20261225-3'},
    'removed_lives': [l['id'] for l in past], 'added_lives': [],
    'images': json.load(open(W + '/image_check.json', encoding='utf-8')),
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
