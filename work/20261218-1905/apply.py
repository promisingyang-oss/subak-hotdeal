import json, datetime

W = '/workspace/subak-hotdeal/work/20261218-1905'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1905_1218.json', encoding='utf-8'))
OLD = '2026-12-18 15:10'
STAMP = '2026-12-18 19:10'
NOWISO = '2026-12-18T19:10:00+09:00'
KST = datetime.timezone(datetime.timedelta(hours=9))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

# ---- 1) deals: 오늘의집 24건 재확인 유지 ----
n_ohou = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    assert v['status'] == 200 and v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    if x.get('was') is None:
        assert reg in (None, live), (x['id'], reg, live)
        note_txt = (' · 12/18 19:10 재확인(오늘의집 %s원 유지·재고 있음(isSoldOut false)'
                    '·구매가능(isBuyable true)·리뷰 %s → 유지)' % (format(live, ','), v['rev']))
    else:
        assert reg == x['was'], (x['id'], reg, x['was'])
        disc = x['disc']
        assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc)
        note_txt = (' · 12/18 19:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                    '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                    % (format(live, ','), format(reg, ','), disc, v['rev']))
    x['sourceNote'] += note_txt
    x['checked'] = STAMP
    n_ohou += 1
print('ohou updated', n_ohou)
assert n_ohou == 24, n_ohou

# ---- 2) deals: G마켓 b29 1건 재확인 유지 (web_fetch 확인) ----
gm = [x for x in d['deals'] if x['id'] == 'new-20261217-b29']
assert len(gm) == 1
gm = gm[0]
assert gm['checked'] == OLD and gm['source'] == 'G마켓'
assert gm['price'] == 20400 and gm['was'] == 27900 and gm['disc'] == 26
gm['sourceNote'] += (' · 12/18 19:10 재확인(G마켓 20,400원 쿠폰가·기존가 27,900원(26%) 유지'
                     '·무료배송(CJ택배)·12/22(화) 출발 예정·12/23(수)까지 도착 99%'
                     '·상품평 2·구매 3·2개 이상 구매 시 개당 500원 할인·품절 표기 없음 → 유지)')
gm['checked'] = STAMP

# ---- 3) 72시간 경과 확인 (현재 19:10 기준 addedAt <= 2026-12-15 19:10) ----
old = [x['id'] for x in d['deals'] if x.get('addedAt', '') <= '2026-12-15T19:10:00+09:00']
print('addedAt 72h+ :', old)
assert old == [], old
assert len(d['deals']) == 100

d['updatedAt'] = NOWISO

# ---- 4) lives: 19:00 시작 방송 2건 제거 (현재 19:04 기준) ----
cut = datetime.datetime(2026, 12, 18, 19, 4, tzinfo=KST)
removed_lives = [l for l in d['lives'] if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00') <= cut]
kept_lives = [l for l in d['lives'] if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00') > cut]
print('lives removed', [(l['id'], l['date'], l['time'], l['title'][:30]) for l in removed_lives])
assert sorted(l['id'] for l in removed_lives) == sorted(['lv-20261218-15', 'lv-20261218-63128'])
d['lives'] = kept_lives
assert len(d['lives']) == 169, len(d['lives'])
for l in d['lives']:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    assert dt > cut, (l['id'], l['date'], l['time'])
    assert '2026-12-18' <= l['date'] <= '2026-12-25', l['date']

# ---- 5) 보존 필드 확인 ----
for k in ['weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt', 'note']:
    assert d.get(k) == backup.get(k), k
print('preserved fields ok')

json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written. deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
from collections import Counter
print('cats', Counter(x['cat'] for x in d['deals']))
print('sources', Counter(x['source'] for x in d['deals']))
print('checked', Counter(x['checked'] for x in d['deals']))
print('lives by date', Counter(l['date'] for l in d['lives']))
# duplicates
ids=[x['id'] for x in d['deals']]; urls=[x['url'] for x in d['deals']]
print('dup deal ids', len(ids)-len(set(ids)), 'dup deal urls', len(urls)-len(set(urls)))
lids=[l['id'] for l in d['lives']]; lurls=[l['url'] for l in d['lives']]
print('dup live ids', len(lids)-len(set(lids)), 'dup live urls', len(lurls)-len(set(lurls)), 'no image', sum(1 for l in d['lives'] if not l.get('image')))
print('price>=was', sum(1 for x in d['deals'] if x.get('was') and x['price']>=x['was']))
