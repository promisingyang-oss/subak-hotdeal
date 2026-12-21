# -*- coding: utf-8 -*-
import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-2100'
PATH = '/workspace/subak-hotdeal/deals.json'
KST = datetime.timezone(datetime.timedelta(hours=9))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2100_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 21, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 20 and len(set(targets)) == 20
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 20, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 14, '29CM': 6}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 17:05' for x in sel)

# ---- 72시간 규칙: 이번 회차 도래 0건 (다음 도래 내일 00:12 2건) ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [(x['id'], x['cat']) for x in expired])
assert expired == [], expired
for o in sorted(d['deals'], key=lambda x: x['addedAt'])[:4]:
    print('  next', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---- 오늘의집 14건: 유지 ----
kept = 0
for x in sel:
    if x['source'] != '오늘의집':
        continue
    i = x['id']
    v = ver[i]
    assert str(v['status']) == '200', (i, v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
    assert v['sold_word'] is False, (i, v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (i, live, x['price'])
    assert reg == x['was'], (i, reg, x['was'])
    calc = (reg - live) / reg * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], calc)
    x['sourceNote'] += (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                        % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['checked'] = STAMP
    kept += 1
assert kept == 14, kept
print('ohou kept', kept)

# ---- 29CM 6건: 유지 ----
def won(s):
    return int(s.replace(',', '').replace('원', '').strip())

c29 = 0
for x in sel:
    if x['source'] != '29CM':
        continue
    i = x['id']
    r = ver29[i]
    assert r.get('imp') and r.get('price_raw'), (i, r)
    pr = won(r['price_raw'])
    strike = [won(s) for s in r.get('strike') or []]
    assert strike and strike[0] == x['was'], (i, strike, x['was'])
    assert pr == x['price'], (i, pr, x['price'])
    if i == 'new-20261220-a5':
        # 일부 옵션만 일시품절(190 SOLD_OUT, 200~240 ON_STOCK) → 17:05과 동일 상태 유지
        assert r['soldout'] is True and r['onstock'] == 13 and r['soldout_opt'] == 2, (i, r)
        assert x['price'] == 55590 and x['was'] == 109000 and x['disc'] == 49, (i, x['price'])
        x['sourceNote'] += (' · 12/21 %s 재확인(29CM 화면 표시가 55,590원·정가 109,000원(49%%) 유지'
                            '·일부 옵션 일시품절(사이즈 190 SOLD_OUT·나머지 200~240 5개 ON_STOCK)·상품 판매중) → 유지'
                            % STAMP[11:])
    else:
        assert r['soldout'] is False, (i, r)
        x['sourceNote'] += (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·옵션 ON_STOCK·품절 표기 없음) → 유지'
                            % (STAMP[11:], format(pr, ','), format(x['was'], ','), x['disc']))
    x['checked'] = STAMP
    c29 += 1
assert c29 == 6, c29
print('29cm kept', c29)
assert kept + c29 == 20

# ---- 라이브: 지난 방송 제거 & 신규 보충 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed))
for r in sorted(removed, key=lambda r: (r[1], r[2], r[0])):
    print('  ', r)
expected_removed = ['lv-20261221-2030', 'lv-20261221-2031', 'lv-20261221-2127020']
assert sorted(r[0] for r in removed) == sorted(expected_removed), removed

new_lives = []  # 21:05 재수집: 20:00 이후 신규 등장 육아·키즈·식료품 방송 0건
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

assert len(d['lives']) == 119, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past
assert all('2026-12-22' <= l['date'] <= '2026-12-28' for l in d['lives'])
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
print('cats:', dict(sorted(Counter(x['cat'] for x in d['deals']).items(), key=lambda kv: -kv[1])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
