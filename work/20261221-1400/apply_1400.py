# -*- coding: utf-8 -*-
import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1400'
PATH = '/workspace/subak-hotdeal/deals.json'
KST = datetime.timezone(datetime.timedelta(hours=9))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1400_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = json.load(open(W + '/verify29.json', encoding='utf-8'))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 14, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 25 and len(set(targets)) == 25
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 25, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 22, '29CM': 2, 'G마켓': 1}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 10:13' for x in sel)

# ---- 72시간 규칙: 이번 회차 도래 0건 (다음 도래 18:10 2건) ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [x['id'] for x in expired])
assert expired == [], [x['id'] for x in expired]
oldest = min(d['deals'], key=lambda x: x['addedAt'])
print('oldest addedAt', oldest['id'], oldest['addedAt'], round((now - datetime.datetime.fromisoformat(oldest['addedAt'])).total_seconds() / 3600, 2), 'h')
nxt = sorted(d['deals'], key=lambda x: x['addedAt'])[:4]
for o in nxt:
    print('  next', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

ver29by = {r['id']: r for r in ver29}

def won(s):
    return int(re.sub(r'[^0-9]', '', s))

# ---- 유지 25건: 오늘의집 22 · 29CM 2 · G마켓 1 ----
kept = 0
for x in sel:
    i = x['id']
    if x['source'] == '오늘의집':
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
    elif x['source'] == '29CM':
        r = ver29by[i]
        assert 'error' not in r, (i, r)
        pr = won(r['price_raw'])
        strike = r['strike'][0] if r['strike'] else None
        assert strike and won(strike) == x['was'], (i, strike, x['was'])
        assert pr == x['price'], (i, pr, x['price'])
        assert r['soldout'] is False, (i, r['soldout'])
        h = open(W + '/pages/%s.html' % i, encoding='utf-8').read()
        assert h.count('isSoldOut\\":false') >= 1 and h.count('ON_STOCK') >= 1 and h.count('SOLD_OUT') == 0, i
        assert h.count('품절') == 0, i
        x['sourceNote'] += (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지'
                            '·상품 재고 ON_STOCK(frontItemStockStatus)·품절 표기 없음) → 유지'
                            % (STAMP[11:], format(pr, ','), format(x['was'], ','), x['disc']))
        x['checked'] = STAMP
        kept += 1
    elif x['source'] == 'G마켓':
        # web_fetch 재확인: 할인률 76% · 기존가 39,600원 · 쿠폰가 9,290원 · 무료배송(한진택배) · 12/22(화) 출발 예정 · 품절 표기 없음
        assert i == 'new-20261221-2' and x['price'] == 9290 and x['was'] == 39600 and x['disc'] == 76, (i, x['price'], x['was'], x['disc'])
        x['sourceNote'] += (' · 12/21 %s 재확인(G마켓 상품 페이지 web_fetch · 할인률 76%%·기존가 39,600원·쿠폰가 9,290원 유지'
                            '·무료배송(한진택배, 제주 3,000/도서산간 5,000)·12/22(화) 출발 예정·12/23(수) 도착 확률 88%%·품절 표기 없음) → 유지'
                            % STAMP[11:])
        x['checked'] = STAMP
        kept += 1
    else:
        raise AssertionError(i)
assert kept == 25, kept
print('kept', kept)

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
assert sorted(r[0] for r in removed) == ['lv-20261221-2123799'], removed

new_lives = [
 {'id': 'lv-20261223-2117823', 'date': '2026-12-23', 'time': '20:00', 'platform': '네이버 쇼핑라이브',
  'title': '보넬드 연말파티는 토마토/당근/케일과 함께🎀🎅',
  'tag': '보넬드 베스트 특가💛',
  'note': '보넬드 · [100% NFC 케일 착즙] 보넬드 아이엠 클렌즈 케일 1L×3개 48,900원 → 40,900원(16%) · 무료배송 (12/21 14:04 네이버 캘린더 dc:2 푸드 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2117823',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMTZfMjY2/MDAxNzk3MzkzODc5OTg0.KzDSLtbrLEC05iM61hZnETDq5af2g4UYavRFEIcEoWsg.otbGCZgjTcKfrgtT8QUxpSp9yoDHXqe6uU8csNks79Eg.JPEG/image.jpg?type=w600_q90'},
]
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

assert len(d['lives']) == 128, len(d['lives'])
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

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
