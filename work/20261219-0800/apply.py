import json, datetime, sys
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261219-0800'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0800_1219.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
OLD = '2026-12-18 23:10'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)

assert now.strftime('%Y-%m-%d') == '2026-12-19' and now.hour == 8, now

# ---- 1) 오늘의집 24건 ----
n_ohou = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    assert str(v['status']) == '200', (x['id'], v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    assert reg == x['was'], (x['id'], reg, x['was'])
    disc = x['disc']
    assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg - live) / reg * 100)
    note = (' · 12/19 %s 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
            % (STAMP[11:], format(live, ','), format(reg, ','), disc, v['rev']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    n_ohou += 1
print('ohou kept', n_ohou)
assert n_ohou == 24, n_ohou

# ---- 2) G마켓 1건 (web_fetch 확인) ----
GM = {
 'new-20261217-b29': (
   " · 12/19 %s 재확인(web_fetch: G마켓 20,400원 쿠폰가·기존가 27,900원(26%%) 유지·무료배송(CJ택배)·12/23(수) 출발 예정·12/24(목)까지 도착 99%%·2개 이상 구매 시 개당 500원 할인·품절 표기 없음 → 유지 · 출발·도착 문구 12/23(수) 출발·12/24(목) 도착 99%%로 정정)" % STAMP[11:],
   "무료배송(CJ택배) · 경북산 부사 5kg 대과 · 표기 정가 27,900원, 누구나 쿠폰 적용가 20,400원 · 12/23(수) 출발 예정 · 12/24(목)까지 도착 99%",
 ),
}
n_gm = 0
for x in d['deals']:
    if x['id'] in GM:
        assert x['checked'] == OLD and x['source'] == 'G마켓', x['id']
        note, cond = GM[x['id']]
        x['sourceNote'] += note
        if cond:
            x['condition'] = cond
        x['checked'] = STAMP
        n_gm += 1
print('gm kept', n_gm)
assert n_gm == 1, n_gm

# ---- 3) 보존 필드 확인 (weekend·gonggu·lives 및 메타) ----
for k in ('weekend', 'gonggu', 'lives', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

# ---- 4) 72시간 경과 확인 ----
expired = []
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    age = (now - a).total_seconds() / 3600
    if age >= 72:
        expired.append((x['id'], x['addedAt'], round(age, 2)))
print('expired >=72h:', expired)
assert not expired, expired
oldest = sorted((datetime.datetime.fromisoformat(x['addedAt']), x['id']) for x in d['deals'])[:3]
print('oldest addedAt:', [(i, a.strftime('%Y-%m-%d %H:%M')) for a, i in oldest])

# ---- 5) updatedAt ----
d['updatedAt'] = NOWISO

# ---- 6) 검증 ----
from collections import Counter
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

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

print('written', NOWISO)
