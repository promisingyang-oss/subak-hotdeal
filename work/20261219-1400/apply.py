import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261219-1400'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1400_1219.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
OLD = '2026-12-19 10:04'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-19' and now.hour == 14, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)

# ---- 1) 오늘의집 11건 ----
n = 0
for x in sel:
    if x['source'] != '오늘의집':
        continue
    assert x['checked'] == OLD, x['id']
    v = ver[x['id']]
    assert str(v['status']) == '200', (x['id'], v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    if x['was'] is not None:
        assert reg == x['was'], (x['id'], reg, x['was'])
        disc = x['disc']
        assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg - live) / reg * 100)
    note = (' · 12/19 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
            % (STAMP[11:], format(live, ','), format(reg, ',') if x['was'] is not None else '-',
               x['disc'] if x['disc'] is not None else '-', v['rev']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    n += 1
print('ohou kept', n)
assert n == 11, n

# ---- 2) 29CM 10건 ----
n = 0
for x in sel:
    if x['source'] != '29CM':
        continue
    assert x['checked'] == OLD, x['id']
    r = v29[x['id']]
    assert r.get('imp') and r.get('price_raw'), (x['id'], r)
    live = int(r['price_raw'].replace(',', '').replace('원', '').strip())
    assert live == x['price'], (x['id'], live, x['price'])
    strike = r.get('strike') or []
    reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x['was']
    assert reg == x['was'], (x['id'], reg, x['was'])
    if x['id'] == 'new-20261217-a5':
        note = (' · 12/19 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·일부 사이즈 일시품절, '
                '나머지 사이즈 판매중·상품 판매중) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    else:
        note = (' · 12/19 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·품절 표기 없음) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    n += 1
print('29cm kept', n)
assert n == 10, n

# ---- 3) G마켓 4건 (web_fetch 확인) ----
GM = {
 'new-20261218-4': (" · 12/19 %s 재확인(web_fetch: G마켓 20,930원 쿠폰가·기존가 93,000원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·제주/도서산간 3,000원·어린이제품 안전인증·품절 표기 없음 → 유지)" % STAMP[11:]),
 'new-20261218-5': (" · 12/19 %s 재확인(web_fetch: G마켓 13,430원 쿠폰가·기존가 59,600원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·제주/도서산간 3,000원·어린이제품 안전인증·품절 표기 없음 → 유지)" % STAMP[11:]),
 'new-20261218-6': (" · 12/19 %s 재확인(web_fetch: G마켓 42,830원 쿠폰가·기존가 61,000원(29%%) 유지·롯데백화점·블랙야크키즈 폴라 ABKSHW4907(180~240mm)·무료배송·12/22(화) 출발 예정·12/23(수)까지 도착 확률 99%%·품절 표기 없음 → 유지)" % STAMP[11:]),
 'new-20261217-c1': (" · 12/19 %s 재확인(web_fetch: G마켓 9,300원 쿠폰가·기존가 41,300원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·제주/도서산간 3,000원·어린이제품 공급자적합성확인·품절 표기 없음 → 유지)" % STAMP[11:]),
}
n = 0
for x in sel:
    if x['source'] != 'G마켓':
        continue
    assert x['id'] in GM and x['checked'] == OLD, x['id']
    x['sourceNote'] += GM[x['id']]
    x['checked'] = STAMP
    n += 1
print('gm kept', n)
assert n == 4, n
assert n + 11 + 10 == 25

# ---- 4) 라이브: 지난 방송(<= now) 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 1 and removed[0][0] == 'lv-20261219-2124662', removed

# ---- 5) 보존 필드 확인 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k
assert len(d['lives']) == len(backup['lives']) - 1

# ---- 6) 72시간 경과 확인 ----
expired = []
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    age = (now - a).total_seconds() / 3600
    if age >= 72:
        expired.append((x['id'], x['addedAt'], round(age, 2)))
print('expired >=72h:', expired)
assert not expired, expired
oldest = sorted((datetime.datetime.fromisoformat(x['addedAt']), x['id']) for x in d['deals'])[:3]
print('oldest addedAt:', [(i, a.strftime('%Y-%m-%d %H:%M'), round((now-a).total_seconds()/3600,2)) for a, i in oldest])

# ---- 7) updatedAt ----
d['updatedAt'] = NOWISO

deals = d['deals']
assert len(deals) == 100, len(deals)
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert all(x['image'] for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
print('checked dist:', dict(sorted(Counter(x['checked'] for x in deals).items())))
print('cats:', dict(Counter(x['cat'] for x in deals)))
print('sources:', dict(Counter(x['source'] for x in deals)))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))
print('live id dup:', len(d['lives']) - len({l['id'] for l in d['lives']}), 'url dup:', len(d['lives']) - len({l['url'] for l in d['lives']}))
print('live empty image:', sum(1 for l in d['lives'] if not l.get('image')))
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
print('past lives remaining:', len(past))
assert not past
nxt = sorted([l for l in d['lives']], key=lambda l: (l['date'], l['time']))[:3]
print('next lives:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in nxt])
assert d['weekend'] == backup['weekend'] and d['gonggu'] == backup['gonggu']

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

print('written', NOWISO, STAMP)
