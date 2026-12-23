# -*- coding: utf-8 -*-
import json, datetime, re, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261223-1900'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 23, 19, 0, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1900_1223.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
vc = json.load(open(W + '/verify_cands.json', encoding='utf-8'))
imgc = json.load(open(W + '/imgcheck.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


# ---------- 1) targets: checked 15:07 group, 25 items (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] == '2026-12-23 15:07' for x in sel)
oldest = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 15:07']
assert len(oldest) == 25 and set(oldest) == tset

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue

REPLACE_ID = 'new-20261223-b36'  # 가격 인상 9,900 -> 10,900 (68% -> 65%)
kept = []
for x in sel:
    i = x['id']
    assert x['source'] == '오늘의집', (i, x['source'])
    gid = x['url'].split('/goods/')[1].split('?')[0]
    v = oh[gid]
    page = open(W + '/pages/ohou_%s.html' % gid, encoding='utf-8').read()
    m = re.search(r'"goodsStatus":"([^"]+)"', page)
    gs = m.group(1) if m else None
    assert v['status'] == 200, (i, v.get('status'))
    assert gs == 'ON_SALE' and v['isSelling'] is True, (i, gs, v.get('isSelling'))
    assert v['isSoldOut'] is False and v['isBuyable'] is True and not v['soldout_word'], (i, v.get('isSoldOut'), v.get('isBuyable'), v.get('soldout_word'))
    if i == REPLACE_ID:
        assert v['price'] == 10900 and x['price'] == 9900, (v['price'], x['price'])
        assert v['was'] == x['was'] == 31900 and v['disc'] == 65 and x['disc'] == 68, (v['was'], v['disc'])
        continue
    assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], \
        (i, v['price'], x['price'], v['was'], x['was'], v['disc'], x['disc'])
    kept.append(i)

assert len(kept) == 24
print('kept verified:', len(kept), 'replace:', REPLACE_ID)

# ---------- 2) update sourceNote + checked for the 24 kept targets ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    gid = x['url'].split('/goods/')[1].split('?')[0]
    v = oh[gid]
    txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(v['reviewCount'], ','))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) replace new-20261223-b36 (price increased) with new-20261223-c7 (양파) ----------
KEYS = ["id", "name", "brand", "price", "was", "disc", "unitLabel", "unitValue", "unitBase", "unitWord",
        "badges", "condition", "source", "sourceNote", "checked", "url", "refUrl", "note", "ages", "cat", "emoji", "image", "addedAt"]

GID = '3937760'
r = vc[GID]
img = imgc[GID]
assert r['status'] == 200 and r['goodsStatus'] == 'ON_SALE' and r['isSelling'] is True, GID
assert r['isSoldOut'] is False and r['isBuyable'] is True and not r['soldout_word'], GID
price, was = r['price'], r['was']
disc = int((was - price) / was * 100)
assert disc == r['disc'] == 67, (disc, r['disc'])
assert img['ok'] and img['status'] == 200 and min(img['w'], img['h']) >= 640, img
assert price == 6600 and was == 20000
assert r['reviewCount'] == 838 and str(r['reviewAvg']) == '4.7', (r['reviewCount'], r['reviewAvg'])
assert str(r['isFreeDelivery']) == 'True'

NEW_ID = 'new-20261223-c7'
assert not any(x['id'] == NEW_ID for x in d['deals'])
assert not any(x['url'] == 'https://store.ohou.se/goods/%s' % GID for x in d['deals'])
assert not any(x['name'] == r['name'] for x in d['deals'])

new_row = dict(zip(KEYS, [
    NEW_ID,
    '늘신선 [익산] 산지에서 바로오는 햇 양파 5kg / 3kg / 10kg 실중량 농협선별',
    '늘신선',
    price,
    was,
    disc,
    '100g당',
    220,
    3000,
    'g',
    ['무료배송'],
    '20,000 → 6,600원(67%) · 무료배송(제주/도서산간 1,000원) · 3kg/5kg/10kg [특품] 실중량 선택(최저가 옵션 3kg 기준) · 100g당 220원 · 평일 14:00까지 결제 시 · 12/28(월) 이내 도착 92% · 리뷰 838(4.7) · 구매 9위 쌀·채소 · 상품 쿠폰 660원',
    '오늘의집',
    '%s 오늘의집 상품 페이지 확인 · 정가 20,000원 → 6,600원(67%%) · 늘신선 [익산] 산지에서 바로오는 햇 양파 5kg / 3kg / 10kg 실중량 농협선별(옵션 [특품] 단단 양파 3kg·5kg·10kg 실중량·최저가 옵션 3kg 기준) · 무료배송(일반택배, 제주도/도서산간 지역 1,000원) · 평일 14:00까지 결제 시 · 12/28(월) 이내 도착 92%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 4.7·리뷰 838·스크랩 514 · 구매 9위 쌀·채소 · 상품 쿠폰 660원 · 이미지 og:image HTTP 200·%d×%d(640px 이상) · 교체 사유: 가격 인상(9,900원→10,900원, 68%%→65%%)된 늘신선 [고창] 김민상 농부 황토밭 꿀밤고구마(new-20261223-b36)를 내려 같은 과일·채소 카테고리의 새 특가로 대체 등록' % (
        CHECKED, img['w'], img['h']),
    CHECKED,
    'https://store.ohou.se/goods/%s' % GID,
    '',
    '늘신선 익산 햇 양파 3kg~10kg. 67% 할인 6,600원, 100g당 220원(3kg 기준), 무료배송, 리뷰 838(4.7), 구매 9위 쌀·채소.',
    ['family', 'kids'],
    '과일·채소',
    '🧅',
    img['url'],
    STAMP,
]))

rep_idx = [i for i, x in enumerate(d['deals']) if x['id'] == REPLACE_ID]
assert len(rep_idx) == 1
d['deals'][rep_idx[0]] = new_row
print('  replaced', REPLACE_ID, '->', NEW_ID, new_row['name'], new_row['price'], new_row['was'], new_row['disc'])


# ---------- 4) lives: remove started broadcasts (<= NOW), no additions ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 2 and all(l['time'] == '19:00' and l['date'] == '2026-12-23' for l in past), [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

d['updatedAt'] = STAMP

# ---------- 5) validations ----------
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
# targets: only sourceNote/checked changed (kept 24)
for old in backup['deals']:
    if old['id'] in set(kept):
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
assert d['deals'][rep_idx[0]]['id'] == NEW_ID
assert REPLACE_ID not in {x['id'] for x in deals}
# lives
assert d['lives'] == [l for l in backup['lives'] if live_dt(l) > NOW]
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
print('next live:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in sorted(d['lives'], key=lambda x: (x['date'], x['time']))[:4]])
json.dump({'checked': CHECKED, 'stamp': STAMP, 'kept': kept, 'removed_lives': [l['id'] for l in past], 'added_lives': [], 'replaced': {REPLACE_ID: NEW_ID}},
          open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
