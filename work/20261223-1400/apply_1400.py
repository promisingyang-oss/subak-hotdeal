# -*- coding: utf-8 -*-
import json, datetime, re, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261223-1400'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 23, 14, 0, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1400_1223.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
vc = json.load(open(W + '/verify_cands.json', encoding='utf-8'))
imgc = json.load(open(W + '/imgcheck.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


# ---------- 1) targets: 11:20 remaining 11 (a26~a36) + 11:24 first 14 (b1~b14) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] in ('2026-12-23 11:20', '2026-12-23 11:24') for x in sel)
oldest1120 = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 11:20']
oldest1124 = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 11:24']
assert targets == oldest1120 + oldest1124[:14], targets
assert all(x['source'] == '오늘의집' for x in sel)

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261220-c6'], overdue
assert 'new-20261220-c6' not in tset

for x in sel:
    i = x['id']
    gid = x['url'].split('/goods/')[1].split('?')[0]
    v = oh[gid]
    assert v['status'] == 200, (i, v.get('status'))
    assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], (i, v['price'], x['price'], v['was'], x['was'], v['disc'], x['disc'])
    assert v['isSoldOut'] is False and v['isBuyable'] is True and not v['soldout_word'], (i, v.get('isSoldOut'), v.get('isBuyable'), v.get('soldout_word'))

# ---------- 2) update sourceNote + checked for the 25 verified targets ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    gid = x['url'].split('/goods/')[1].split('?')[0]
    v = oh[gid]
    txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(v['reviewCount'], ','))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) replace 72h-overdue new-20261220-c6 with new-20261223-c5 ----------
KEYS = ["id", "name", "brand", "price", "was", "disc", "unitLabel", "unitValue", "unitBase", "unitWord",
        "badges", "condition", "source", "sourceNote", "checked", "url", "refUrl", "note", "ages", "cat", "emoji", "image", "addedAt"]

GID = '3109414'
r = vc[GID]
img = imgc[GID]
assert r['status'] == 200 and r['isSoldOut'] is False and r['isBuyable'] is True and not r['soldout_word'], GID
price, was = r['price'], r['was']
disc = int((was - price) / was * 100)
assert disc == r['disc'] == 62, (disc, r['disc'])
assert img['ok'] and img['status'] == 200 and min(img['w'], img['h']) >= 640, img
assert price == 13900 and was == 36900
assert r['reviewCount'] == 25045 and str(r['reviewAvg']) == '4.6', (r['reviewCount'], r['reviewAvg'])

NEW_ID = 'new-20261223-c5'
assert not any(x['id'] == NEW_ID for x in d['deals'])
assert not any(x['url'] == 'https://store.ohou.se/goods/%s' % GID for x in d['deals'])

new_row = dict(zip(KEYS, [
    NEW_ID,
    '산해직송 국내산 대추방울토마토 2kg 로얄엄선 외 스테비아 / 완숙토마토',
    '산해직송',
    price,
    was,
    disc,
    '100g당',
    round(price / 2000 * 100),
    2000,
    'g',
    ['무료배송'],
    '36,900 → 13,900원(62%) · 무료배송(제주/도서산간 5,000원) · 대추방울토마토 2kg/5kg·스테비아 1kg/2kg·완숙토마토 2kg/5kg(최저가 옵션 2kg 기준) · 100g당 695원 · 12/28(월) 이내 도착 92% · 평점 4.6 · 리뷰 25,045 · 구매 15위 과일',
    '오늘의집',
    '%s 오늘의집 상품 페이지 확인 · 정가 36,900원 → 13,900원(62%%) · 국내산 대추방울토마토 2kg 로얄엄선 외 스테비아/완숙토마토(옵션: 대추 방울토마토 로얄과 2kg·5kg / 스테비아 방울토마토 1kg(500g×2팩)·2kg(500g×4팩) / 완숙토마토 2kg·5kg·최저가 옵션 2kg 기준·원산지 국내산) · 무료배송(일반택배, 제주도/도서산간 지역 5,000원) · 12/28(월) 이내 도착 예정 92%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.6·리뷰 25,045·스크랩 2,991 · 구매 15위 과일 · 이미지 og:image HTTP 200·%d×%d(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-20 14:06) 상품 대체 등록(구 new-20261220-c6)' % (
        CHECKED, img['w'], img['h']),
    CHECKED,
    'https://store.ohou.se/goods/%s' % GID,
    '',
    '산해직송 국내산 대추방울토마토 2kg 로얄엄선. 62% 할인 13,900원, 100g당 695원, 무료배송, 리뷰 25,045(4.6), 구매 15위 과일.',
    ['family', 'kids'],
    '과일·채소',
    '🍅',
    img['url'],
    STAMP,
]))

rep_idx = [i for i, x in enumerate(d['deals']) if x['id'] == 'new-20261220-c6']
assert len(rep_idx) == 1
d['deals'][rep_idx[0]] = new_row
print('  replaced new-20261220-c6 ->', NEW_ID, new_row['name'], new_row['price'], new_row['was'], new_row['disc'])

# ---------- 4) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert [l['id'] for l in past] == ['lv-20261223-2105370'], [l['id'] for l in past]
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
ids = {x['id'] for x in deals}
assert 'new-20261220-c6' not in ids and NEW_ID in ids
for k in ['note', 'weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
# untouched deals identical (non-target and not overdue)
for old in backup['deals']:
    if old['id'] in tset or old['id'] == 'new-20261220-c6':
        continue
    cur = next(x for x in deals if x['id'] == old['id'])
    assert cur == old, old['id']
# targets: only sourceNote/checked changed
for old in backup['deals']:
    if old['id'] in tset:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
# lives
assert len(d['lives']) == len(backup['lives']) - len(past)
assert [l for l in d['lives']] == [l for l in backup['lives'] if l['id'] not in [p['id'] for p in past]]
assert len({x['id'] for x in d['lives']}) == len(d['lives'])
assert len({x['url'] for x in d['lives']}) == len(d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
assert not [l for l in d['lives'] if not l.get('image')]
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys)

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied deals', len(deals), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'], 'checked', CHECKED)
print('checked dist:', collections.Counter(x['checked'] for x in deals))
print('cats:', collections.Counter(x['cat'] for x in deals))
print('sources:', collections.Counter(x['source'] for x in deals))
print('live platforms:', collections.Counter(x['platform'] for x in d['lives']))
print('live dates:', sorted(collections.Counter(x['date'] for x in d['lives']).items()))
print('next live:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in sorted(d['lives'], key=lambda x: (x['date'], x['time']))[:3]])
json.dump({'checked': CHECKED, 'stamp': STAMP, 'leaves': [l['id'] for l in past], 'added_lives': [], 'replaced': {'new-20261220-c6': NEW_ID}},
          open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
