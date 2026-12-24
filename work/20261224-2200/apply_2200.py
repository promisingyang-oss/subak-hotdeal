# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-2200'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 22, 5, tzinfo=KST):
    sys.exit('too early (before 22:05)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2200_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: checked 2026-12-24 18:10 group, 23 items ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 23, len(sel)
assert all(x['checked'] == '2026-12-24 18:10' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 18:10']
assert len(group) == 23 and set(group) == tset, group
src_cnt = collections.Counter(x['source'] for x in sel)
print('sources of targets:', dict(src_cnt))
assert dict(src_cnt) == {'29CM': 5, '오늘의집': 18}, src_cnt

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 12 * 3600]
print('next due <=12h:', soon)

# ---------- 3) verify 23 targets: all kept ----------
kept = []
for x in sel:
    i = x['id']
    if x['source'] == '오늘의집':
        v = oh[i]
        assert v['status'] == 200, (i, v.get('status'))
        assert int(v['price']) == x['price'], (i, v['price'], x['price'])
        assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
        assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
        assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
        rev = int(v['rev'])
        txt = ('12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(rev, ',')))
    else:
        pid = x['url'].split('/products/')[1].split('?')[0]
        v = v29[pid]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['totalDiscountedItemPrice'] == x['price'], (i, v['totalDiscountedItemPrice'], x['price'])
        assert v['consumerPrice'] == x['was'], (i, v['consumerPrice'], x['was'])
        assert abs(v['totalDiscountedRate'] - x['disc']) <= 1, (i, v['totalDiscountedRate'], x['disc'])
        assert v['avail'] == 'InStock' and v['soldOutOpt'] == 0 and v['soldword'] is False, (i, v['avail'], v['soldOutOpt'])
        if v['reviews']:
            revtxt = '리뷰 %s(%s)' % (format(int(v['reviews']), ','), v['rating'])
        else:
            revtxt = '리뷰 없음'
        txt = ('12/24 %s 재확인(29CM %s원·정가 %s원(%s%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], revtxt))
    kept.append(i)
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED
assert len(kept) == 23
print('kept verified:', len(kept))

# ---------- 4) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 0, [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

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

for oldx in backup['deals']:
    oid = oldx['id']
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

assert [l['id'] for l in d['lives']] == [l['id'] for l in backup['lives']]
assert len(d['lives']) == 57, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 57
assert len({l['url'] for l in d['lives']}) == 57
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
assert d['lives'] == backup['lives']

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
    'replaced': {},
    'removed_lives': [], 'added_lives': [],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
