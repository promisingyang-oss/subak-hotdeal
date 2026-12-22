# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261223-0800'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
NOWISO = STAMP

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0800_1223.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions: 20건 (2026-12-22 23:05 구간) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 20, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 20}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-22 23:05' for x in sel)

kept = []
for x in sel:
    i = x['id']; v = oh[i]
    assert v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']) and str(v['reg']) == str(x['was']), (i, v, x['price'], x['was'])
    assert abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0, (i, x['disc'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)
    kept.append(i)
assert len(kept) == 20 and set(kept) == tset

# ---------- 2) apply checked + sourceNote for 20 kept ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    v = oh[i]
    txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) 72시간 규칙 ----------
expired = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', expired)
assert expired == [], expired
o = min(d['deals'], key=lambda x: x['addedAt'])
print('  oldest', o['id'], o['addedAt'], round((NOW - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 3), 'h',
      '-> due', (datetime.datetime.fromisoformat(o['addedAt']) + datetime.timedelta(hours=72)).strftime('%m-%d %H:%M'))
print('  next due hours left:', round((datetime.datetime.fromisoformat(o['addedAt']) + datetime.timedelta(hours=72) - NOW).total_seconds() / 3600, 2))

# ---------- 4) lives: 지난 방송 제거 (<= CHECKED) ----------
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past))
assert past == [], past
# 라이브 신규 0건(08시 캘린더 재수집: 후보 id 차집합 0, 육아·키즈·식료품 신규 0) — lives 그대로
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

# ---------- 5) 보존·최종 검증 ----------
for k in ['weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    if x.get('was'):
        assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'])
assert all(x['checked'] <= CHECKED for x in d['deals'])
for k in range(len(backup['deals'])):
    a0, b0 = d['deals'][k], backup['deals'][k]
    assert a0['id'] == b0['id']
    if a0['id'] not in tset:
        assert a0 == b0, a0['id']
    else:
        assert a0['price'] == b0['price'] and a0['was'] == b0['was'] and a0['disc'] == b0['disc'], a0['id']
        assert a0['checked'] == CHECKED and a0['sourceNote'].startswith(b0['sourceNote'] + ' · '), a0['id']
        assert {k2: v2 for k2, v2 in a0.items() if k2 not in ('checked', 'sourceNote')} == \
               {k2: v2 for k2, v2 in b0.items() if k2 not in ('checked', 'sourceNote')}, a0['id']
assert d['lives'] == backup['lives']
assert len(d['lives']) == 85, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 85 and len({l['url'] for l in d['lives']}) == 85
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
assert not [x for x in d['deals'] if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]

json.dump(d, open('/workspace/subak-hotdeal/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied checked', CHECKED, 'updatedAt', STAMP, 'deals', len(d['deals']), 'lives', len(d['lives']))
print(Counter(x['checked'] for x in d['deals']))
print(Counter(x['source'] for x in d['deals']))
print(Counter(x['cat'] for x in d['deals']))
print('lives by date:', sorted(Counter(l['date'] for l in d['lives']).items()))
print('lives by platform:', Counter(l['platform'] for l in d['lives']))
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('next live:', earliest['date'], earliest['time'], earliest['platform'], earliest['title'])

# ---------- 6) build & EMBEDDED check ----------
r = subprocess.run([sys.executable, 'build.py'], cwd='/workspace/subak-hotdeal', capture_output=True, text=True)
print('build rc', r.returncode, r.stdout.strip()[-300:], r.stderr.strip()[-300:])
html = open('/workspace/subak-hotdeal/index.html', encoding='utf-8').read()
m = re.search(r'const EMBEDDED\s*=\s*(\{.*?\});\s*\n', html, re.S)
if not m:
    m = re.search(r'EMBEDDED\s*=\s*(\{.*\})', html)
assert m, 'EMBEDDED not found'
emb = json.loads(m.group(1))
assert emb == d, 'EMBEDDED mismatch'
print('EMBEDDED matches deals.json:', len(emb['deals']), len(emb['lives']), len(emb['weekend']), len(emb['gonggu']), emb['updatedAt'])
