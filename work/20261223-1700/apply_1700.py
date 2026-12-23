# -*- coding: utf-8 -*-
import json, datetime, re, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261223-1700'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 23, 17, 0, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1700_1223.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


# ---------- 1) targets: checked 13:08 group, 25 items (29CM 5 + 오늘의집 20) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] == '2026-12-23 13:08' for x in sel)
oldest = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 13:08']
assert len(oldest) == 25 and set(oldest) == tset

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue

for x in sel:
    i = x['id']
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        page = open(W + '/pages/ohou_%s.html' % gid, encoding='utf-8').read()
        m = re.search(r'"goodsStatus":"([^"]+)"', page)
        gs = m.group(1) if m else None
        assert v['status'] == 200, (i, v.get('status'))
        assert gs == 'ON_SALE' and v['isSelling'] is True, (i, gs, v.get('isSelling'))
        assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], (i, v['price'], x['price'], v['was'], x['was'], v['disc'], x['disc'])
        assert v['isSoldOut'] is False and v['isBuyable'] is True and not v['soldout_word'], (i, v.get('isSoldOut'), v.get('isBuyable'), v.get('soldout_word'))
    elif x['source'] == '29CM':
        pid = x['url'].split('/products/')[1].split('?')[0]
        v = v29[pid]
        assert v['status'] == 200 and v['avail'] == 'InStock' and v['soldOutOpt'] == 0 and not v['soldword'], (i, v.get('status'), v.get('avail'), v.get('soldOutOpt'), v.get('soldword'))
        assert v['totalDiscountedItemPrice'] == x['price'] and v['consumerPrice'] == x['was'] and v['totalDiscountedRate'] == x['disc'], (i, v['totalDiscountedItemPrice'], x['price'], v['consumerPrice'], x['was'], v['totalDiscountedRate'], x['disc'])
    else:
        raise AssertionError((i, x['source']))

# ---------- 2) update sourceNote + checked for the 25 verified targets ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(v['reviewCount'], ','))
    else:
        pid = x['url'].split('/products/')[1].split('?')[0]
        v = v29[pid]
        rev = '리뷰 없음' if not v.get('reviews') else '리뷰 %s(%s)' % (v['reviews'], str(v['rating']).rstrip('0').rstrip('.') if v.get('rating') is not None else '')
        txt = '12/23 %s 재확인(29CM %s원·정가 %s원(%s%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], rev)
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) lives: remove started broadcasts (<= NOW), no additions ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert [l['id'] for l in past] == ['lv-20261223-62980'], [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

d['updatedAt'] = STAMP

# ---------- 4) validations ----------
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
# targets: only sourceNote/checked changed
for old in backup['deals']:
    if old['id'] in tset:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
# lives
assert d['lives'] == [l for l in backup['lives'] if l['id'] != 'lv-20261223-62980']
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
json.dump({'checked': CHECKED, 'stamp': STAMP, 'leaves': ['lv-20261223-62980'], 'added_lives': [], 'replaced': {}},
          open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
