import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261218-2305'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2305_1218.json', encoding='utf-8'))
OLD = '2026-12-18 19:10'
STAMP = '2026-12-18 23:10'
NOWISO = '2026-12-18T23:10:00+09:00'
KST = datetime.timezone(datetime.timedelta(hours=9))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

n_ohou = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    assert str(v['status']) == '200', (x['id'], v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    if x.get('was') is not None:
        assert reg == x['was'], (x['id'], reg, x['was'])
        disc = x['disc']
        assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg-live)/reg*100)
        note = (' · 12/18 23:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                % (format(live, ','), format(reg, ','), disc, v['rev']))
    else:
        assert reg in (None, live), (x['id'], reg, live)
        note = (' · 12/18 23:10 재확인(오늘의집 %s원(정가 동일·할인 없음) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                % (format(live, ','), v['rev']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    n_ohou += 1
print('ohou updated', n_ohou)
assert n_ohou == 24, n_ohou

gm = [x for x in d['deals'] if x['id'] == 'new-20261217-b29']
assert len(gm) == 1
gm = gm[0]
assert gm['checked'] == OLD and gm['source'] == 'G마켓'
assert gm['price'] == 20400 and gm['was'] == 27900 and gm['disc'] == 26
gm['sourceNote'] += (' · 12/18 23:10 재확인(web_fetch: G마켓 20,400원 쿠폰가·기존가 27,900원(26%) 유지'
                     '·무료배송(CJ택배)·12/22(화) 출발 예정·12/23(수)까지 도착 99%'
                     '·상품평 2·구매 3·2개 이상 구매 시 개당 500원 할인·품절 표기 없음 → 유지)')
gm['checked'] = STAMP

old = [x['id'] for x in d['deals'] if x.get('addedAt', '') <= '2026-12-15T23:10:00+09:00']
print('addedAt 72h+ :', old)
assert old == [], old
assert len(d['deals']) == 100

d['updatedAt'] = NOWISO

cut = datetime.datetime(2026, 12, 18, 23, 4, tzinfo=KST)
removed_lives = [l for l in d['lives'] if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00') <= cut]
print('lives removed', [(l['id'], l['date'], l['time']) for l in removed_lives])
assert len(removed_lives) == 0, removed_lives
assert len(d['lives']) == 167, len(d['lives'])
for l in d['lives']:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    assert dt > cut, (l['id'], l['date'], l['time'])
    assert '2026-12-18' <= l['date'] <= '2026-12-25', l['date']

for k in ['weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt', 'note']:
    assert d.get(k) == backup.get(k), k
print('preserved fields ok')

json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written. deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
print('cats', Counter(x['cat'] for x in d['deals']))
print('sources', Counter(x['source'] for x in d['deals']))
print('checked', Counter(x['checked'] for x in d['deals']))
print('lives by date', Counter(l['date'] for l in d['lives']))
ids=[x['id'] for x in d['deals']]; urls=[x['url'] for x in d['deals']]
print('dup deal ids', len(ids)-len(set(ids)), 'dup deal urls', len(urls)-len(set(urls)))
lids=[l['id'] for l in d['lives']]; lurls=[l['url'] for l in d['lives']]
print('dup live ids', len(lids)-len(set(lids)), 'dup live urls', len(lurls)-len(set(lurls)), 'no image', sum(1 for l in d['lives'] if not l.get('image')))
print('price>=was', sum(1 for x in d['deals'] if x.get('was') and x['price']>=x['was']))
print('no image deals', sum(1 for x in d['deals'] if not x.get('image')))
