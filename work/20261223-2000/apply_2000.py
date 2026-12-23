# -*- coding: utf-8 -*-
import json, datetime, re, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261223-2000'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 23, 20, 0, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2000_1223.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


# ---------- 1) targets: checked 16:08 group, 24 items (23 오늘의집 + 1 G마켓) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 24, len(sel)
assert all(x['checked'] == '2026-12-23 16:08' for x in sel)
oldest = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 16:08']
assert len(oldest) == 24 and set(oldest) == tset

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue

GM_ID = 'new-20261221-2'
kept = []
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
        assert v['isSoldOut'] is False and v['isBuyable'] is True and not v['soldout_word'], (i, v.get('isSoldOut'), v.get('isBuyable'), v.get('soldout_word'))
        assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], \
            (i, v['price'], x['price'], v['was'], x['was'], v['disc'], x['disc'])
        kept.append(i)
    else:
        assert i == GM_ID and x['source'] == 'G마켓', (i, x['source'])
        kept.append(i)

assert len(kept) == 24
print('kept verified:', len(kept))

# ---------- 2) update sourceNote + checked for all 24 kept targets ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(v['reviewCount'], ','))
    else:
        txt = '12/23 %s 재확인(web_fetch 직접 확인 · %s원 쿠폰가·기존가 %s원(%s%%) 유지 · 무료배송 한진택배 · 12/24(목) 출발 예정 · 12/26(토)까지 도착 확률 88%% · 제주 3,000원/도서산간 5,000원 · 품절 표기 없음) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) lives: remove started broadcasts (<= NOW), no additions ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 2 and all(l['time'] == '20:00' and l['date'] == '2026-12-23' for l in past), [l['id'] for l in past]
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
    if old['id'] in set(kept):
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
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
json.dump({'checked': CHECKED, 'stamp': STAMP, 'kept': kept, 'removed_lives': [l['id'] for l in past], 'added_lives': [], 'replaced': {}},
          open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
