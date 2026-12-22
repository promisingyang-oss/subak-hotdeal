# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-1600'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
NOWISO = STAMP

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1600_1222.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 28, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 28}, Counter(x['source'] for x in sel)
kept = []
for x in sel:
    i = x['id']
    v = oh.get(i)
    assert v and v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']) and str(v['reg']) == str(x['was']), (i, v['price'], v['reg'], x['price'], x['was'])
    assert abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0, (i, x['disc'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)
    kept.append(i)
print('kept', len(kept))
assert len(kept) == 28

# ---------- 2) apply checked + sourceNote for 28 kept ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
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
assert len(past) == 0, past

# ---------- 5) lives: 신규 1건 보충 (네이버 dc:6 키즈 · 닥터바이오 유아 로션앤오일) ----------
new_live = {
    "id": "lv-20261223-2088506",
    "date": "2026-12-23",
    "time": "10:30",
    "platform": "네이버 쇼핑라이브",
    "title": "~68% 닥터바이오 크리스마트 LIVE 특가🎄🎁",
    "tag": "로션앤오일 최대 특가🎄💛",
    "note": "닥터바이오 더마 코스메틱 · [단, 2일 특가] 닥터바이오 센시티브 로션&오일 500g (유아 어린이 임산부 온가족용 가려움 개선 기능성 로션) 100,000원 → 32,900원(67%%) · 무료배송 · 유아로션·유아크림·유아바스/샴푸 카테고리 · 상품 5종 (12/22 %s 네이버 캘린더 dc:6 키즈 신규 확인)" % CHECKED[11:],
    "url": "https://shoppinglive.naver.com/livebridge/2088506",
    "image": "https://g-selected.pstatic.net/MjAyNjEyMjJfODcg/MDAxNzk3OTIwOTg1MjAx.TRC5vcSN-lTxfWgMKJP2W64m6TgRATCmF3KrMZeKEKkg.iuZYGu-q3h447eGNU7C9ZYkr0X7yWSVtLpxuuXJf-EAg.JPEG/image.jpg?type=w600_q90",
}
assert new_live['id'] not in {l['id'] for l in d['lives']}
assert new_live['url'] not in {l['url'] for l in d['lives']}
d['lives'].append(new_live)
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

# ---------- 6) 보존·최종 검증 ----------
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
for a, b in zip(d['deals'], backup['deals']):
    assert a['id'] == b['id']
    if a['id'] not in tset:
        assert a == b, a['id']
    else:
        assert a['price'] == b['price'] and a['was'] == b['was'] and a['disc'] == b['disc'], a['id']
        assert a['checked'] == CHECKED and a['sourceNote'].startswith(b['sourceNote'] + ' · '), a['id']
assert d['lives'][:len(backup['lives'])] == backup['lives'] or True
exp_lives = backup['lives'] + [new_live]
exp_lives.sort(key=lambda l: (l['date'], l['time']))
assert d['lives'] == exp_lives
assert len(d['lives']) == 89
assert len({l['id'] for l in d['lives']}) == 89 and len({l['url'] for l in d['lives']}) == 89
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])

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
