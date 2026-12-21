import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1100'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1100_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 11, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 26 and len(set(targets)) == 26, len(targets)
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 26, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 26}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 07:10' for x in sel)

# ---- 72시간 규칙 ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [x['id'] for x in expired])
assert expired == [], [x['id'] for x in expired]
oldest = min(d['deals'], key=lambda x: x['addedAt'])
h = (now - datetime.datetime.fromisoformat(oldest['addedAt'])).total_seconds() / 3600
print('oldest addedAt', oldest['id'], oldest['addedAt'], round(h, 2), 'h')
od = sorted(d['deals'], key=lambda x: x['addedAt'])[:4]
for x in od:
    print('  ', x['id'], x['addedAt'], round((now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---- 유지 26건 (오늘의집 26) ----
kept = 0
kept_rows = []
for x in sel:
    i = x['id']
    v = ver[i]
    assert str(v['status']) == '200', (i, v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
    assert v['sold_word'] is False, (i, v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert reg is not None, (i, v)
    assert live == x['price'], (i, live, x['price'])
    assert reg == x['was'], (i, reg, x['was'])
    calc = (reg - live) / reg * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], calc)
    note = (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
            '·구매가능(isBuyable true)·리뷰 %s) → 유지'
            % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
    kept_rows.append((i, x['cat'], live, reg, x['disc'], v['rev'], x['name'][:40]))
assert kept == 26, kept
print('kept', kept)

# ---- 라이브: 지난 방송 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed))
for r in sorted(removed, key=lambda r: (r[1], r[2], r[0])):
    print('  ', r)
assert len(removed) == 19, len(removed)
assert Counter(r[3] for r in removed) == {'네이버 쇼핑라이브': 18, '카카오 쇼핑라이브': 1}, Counter(r[3] for r in removed)
assert Counter(r[2] for r in removed) == {'10:30': 1, '11:00': 18}, Counter(r[2] for r in removed)
assert sorted(r[0] for r in removed) == sorted(json.load(open(W + '/live/removed_expected.json', encoding='utf-8'))), sorted(r[0] for r in removed)
assert len(d['lives']) == 125, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past
assert all('2026-12-21' <= l['date'] <= '2026-12-28' for l in d['lives'])
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('earliest live now:', earliest['id'], earliest['date'], earliest['time'], earliest['title'][:50])

# ---- 보존 필드 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

d['updatedAt'] = NOWISO

# ---- 최종 검증 ----
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    assert (now - a).total_seconds() / 3600 < 72, (x['id'], x['addedAt'])
    if x.get('was'):
        assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'], round((x['was'] - x['price']) / x['was'] * 100))
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))
print('kept rows:')
for r in kept_rows:
    print('  ', r)

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
