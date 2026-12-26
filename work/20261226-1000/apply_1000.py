# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261226-1000'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if not (datetime.datetime(2026, 12, 26, 10, 0, tzinfo=KST) <= NOW < datetime.datetime(2026, 12, 26, 11, 0, tzinfo=KST)):
    sys.exit('outside 10:xx window')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1000_1226.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: first 26 of the checked 2026-12-26 07:14 group (53) ----------
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-26 07:14']
assert len(group) == 53, len(group)
assert targets == group[:26], set(targets) ^ set(group[:26])
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 26, len(sel)
assert all(x['checked'] == '2026-12-26 07:14' for x in sel)
src_cnt = collections.Counter(x['source'] for x in sel)
print('sources of targets:', dict(src_cnt))
assert dict(src_cnt) == {'오늘의집': 21, '29CM': 5}, src_cnt

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 12 * 3600]
print('next due <=12h:', len(soon), sorted(soon)[:2], sorted(soon)[-1:])

# ---------- 3) verify targets: all kept ----------
kept = []
c29 = 0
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
        txt = ('12/26 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(rev, ',')))
        x['sourceNote'] = x['sourceNote'] + ' · ' + txt
        x['checked'] = CHECKED
        kept.append(i)
    elif x['source'] == '29CM':
        r = ver29[i]
        assert r.get('imp') and r.get('price_raw'), (i, r)
        pr = int(r['price_raw'].replace(',', '').replace('원', '').strip())
        strike = [int(s.replace(',', '').replace('원', '').strip()) for s in r.get('strike') or []]
        assert strike and strike[0] == x['was'], (i, strike, x['was'])
        assert pr == x['price'], (i, pr, x['price'])
        assert r['soldout'] is False and r['soldout_opt'] == 0 and r['onstock'] >= 1, (i, r)
        # review text from detailed 29CM check
        det = json.load(open(W + '/verify29full.json', encoding='utf-8'))
        pid = x['url'].rsplit('/', 1)[-1]
        dv = det.get(pid) or {}
        if dv.get('reviews'):
            rv = '리뷰 %s(%s)' % (dv['reviews'], dv.get('rating') or '-')
        else:
            rv = '리뷰 없음'
        txt = ('12/26 %s 재확인(29CM %s원·정가 %s원(%s%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지' % (
            CHECKED[11:], comma(pr), comma(x['was']), x['disc'], rv))
        x['sourceNote'] = x['sourceNote'] + ' · ' + txt
        x['checked'] = CHECKED
        c29 += 1
    else:
        raise AssertionError((i, x['source']))
assert len(kept) == 21 and c29 == 5, (len(kept), c29)
print('ohou kept:', len(kept), '29cm kept:', c29)

# ---------- 4) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past), [(l['id'], l['date'], l['time'], l['platform']) for l in past])
assert [l['id'] for l in past] == ['lv-20261226-62709'], [l['id'] for l in past]
removed_ids = [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if l['id'] not in set(removed_ids)]
# no new lives this run (calendars diffed: candidate set identical to 09:04)
assert d['lives'] == [l for l in backup['lives'] if l['id'] not in set(removed_ids)]

keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'
assert all(live_dt(l) > NOW for l in d['lives'])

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
assert list(d.keys()) == list(backup.keys())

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

# lives: only the past one removed, everything else identical
assert len(d['lives']) == 62, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 62
assert len({l['url'] for l in d['lives']}) == 62
assert all(l.get('image') for l in d['lives'])
bmap = {l['id']: l for l in backup['lives']}
for l in d['lives']:
    assert l == bmap[l['id']], l['id']

c = collections.Counter(x['checked'] for x in deals)
print('checked dist:', dict(sorted(c.items())))
print('sources:', dict(collections.Counter(x['source'] for x in deals)))
print('cats:', dict(collections.Counter(x['cat'] for x in deals)))
ld = collections.Counter(l['date'] for l in d['lives'])
print('live dates:', dict(sorted(ld.items())))

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({
    'checked': CHECKED, 'stamp': STAMP, 'kept_ohou': kept, 'kept_29cm': c29,
    'replaced': {}, 'removed_lives': removed_ids, 'added_lives': [],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
