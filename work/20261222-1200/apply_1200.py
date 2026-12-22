# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-1200'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1200_1222.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions: 28건 전부 오늘의집, 가격·정가·재고 일치 ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 28, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 28}, Counter(x['source'] for x in sel)
for x in sel:
    i = x['id']; v = ver.get(i)
    assert v and v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']), (i, v['price'], x['price'])
    assert str(v['reg']) == str(x['was']), (i, v['reg'], x['was'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)
    calc = (x['was'] - x['price']) / x['was'] * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], round(calc, 2))

# ---------- 2) apply checked + sourceNote (유지 28) ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    v = ver[i]
    txt = '12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) 72시간 규칙 ----------
expired = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', expired)
assert expired == [], expired
oldest = sorted(d['deals'], key=lambda x: x['addedAt'])[:3]
for o in oldest:
    print('  oldest', o['id'], o['addedAt'], round((NOW - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---------- 4) lives: 지난 방송 제거 (<= NOW) ----------
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past))
for l in sorted(past, key=lambda x: (x['date'], x['time'], x['id'])):
    print('  remove', l['id'], l['date'], l['time'], l['platform'], l['title'][:50])
past_ids = {p['id'] for p in past}
d['lives'] = [l for l in d['lives'] if l['id'] not in past_ids]
assert len(past) == 5, len(past)
assert sum(1 for p in past if p['time'] == '11:30') == 3 and sum(1 for p in past if p['time'] == '12:00') == 2

# ---------- 5) lives: 신규 0건 ----------
new_lives = []
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

# ---------- 6) 보존·최종 검증 ----------
assert d['weekend'] == backup['weekend']
assert d['gonggu'] == backup['gonggu']
for k in ['note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d.get(k) == backup.get(k), k
assert len(d['deals']) == 100
assert [x['id'] for x in d['deals']] == [x['id'] for x in backup['deals']]
assert all(x['checked'] <= CHECKED for x in d['deals'])
for a, b in zip(d['deals'], backup['deals']):
    if a['id'] not in tset:
        assert a == b, a['id']
    else:
        assert a['price'] == b['price'] and a['was'] == b['was'] and a['disc'] == b['disc'], a['id']
        assert a['checked'] == CHECKED and a['sourceNote'].startswith(b['sourceNote'] + ' · '), a['id']
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]

assert len(d['lives']) == len(backup['lives']) - len(past) + len(new_lives) == 93, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
assert all(l['id'] not in {b['id'] for b in backup['lives']} or l in backup['lives'] for l in d['lives'])

json.dump(d, open('/workspace/subak-hotdeal/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied checked', CHECKED, 'updatedAt', STAMP, 'deals', len(d['deals']), 'lives', len(d['lives']))
print(Counter(x['checked'] for x in d['deals']))
print(Counter(x['source'] for x in d['deals']))
print(Counter(x['cat'] for x in d['deals']))
print('lives by date:', sorted(Counter(l['date'] for l in d['lives']).items()))
print('lives by platform:', Counter(l['platform'] for l in d['lives']))
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('next live:', earliest['date'], earliest['time'], earliest['platform'], earliest['title'])

# ---------- 7) build & EMBEDDED check ----------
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
