import json, datetime, re

W = '/workspace/subak-hotdeal/work/20261218-2105'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2105_1218.json', encoding='utf-8'))
OLD = '2026-12-18 17:10'
STAMP = '2026-12-18 21:10'
NOWISO = '2026-12-18T21:10:00+09:00'
KST = datetime.timezone(datetime.timedelta(hours=9))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {x['id']: x for x in json.load(open(W + '/verify29.json', encoding='utf-8'))}

# ---- 1) 오늘의집 11건 ----
n_ohou = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    assert str(v['status']) == '200', (x['id'], v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg'])
    assert live == x['price'], (x['id'], live, x['price'])
    assert reg == x['was'], (x['id'], reg, x['was'])
    disc = x['disc']
    assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg-live)/reg*100)
    x['sourceNote'] += (' · 12/18 21:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                        % (format(live, ','), format(reg, ','), disc, v['rev']))
    x['checked'] = STAMP
    n_ohou += 1
print('ohou updated', n_ohou)
assert n_ohou == 11, n_ohou

# ---- 2) 29CM 10건 ----
n_29 = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '29CM':
        continue
    v = v29[x['id']]
    assert v.get('imp'), (x['id'], v)
    raw = int(re.sub(r'[^\d]', '', v['price_raw']))
    strike = int(re.sub(r'[^\d]', '', v['strike'][0]))
    assert raw == x['price'], (x['id'], raw, x['price'])
    assert strike == x['was'], (x['id'], strike, x['was'])
    disc = x['disc']
    assert abs((strike - raw) / strike * 100 - disc) < 1.0, (x['id'], disc)
    if x['id'] == 'new-20261217-a5':
        assert v['soldout'] is True
        x['sourceNote'] += (' · 12/18 21:10 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지'
                            '·일부 사이즈 일시품절(90·150), 100~140 판매중·상품 판매중 → 유지)'
                            % (format(raw, ','), format(strike, ','), disc))
    else:
        assert v['soldout'] is False, (x['id'], v['soldout_ctx'])
        x['sourceNote'] += (' · 12/18 21:10 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지'
                            '·품절 표기 없음 → 유지)' % (format(raw, ','), format(strike, ','), disc))
    x['checked'] = STAMP
    n_29 += 1
print('29cm updated', n_29)
assert n_29 == 10, n_29

# ---- 3) G마켓 4건 (web_fetch 확인) ----
gm_notes = {
 'new-20261218-4': (' · 12/18 21:10 재확인(G마켓 20,930원 쿠폰가·기존가 93,000원(77%) 유지·페이퍼플레인키즈'
                    '·무료배송 한진택배·오늘출발 12/21(월) 출발 예정·12/22(화)까지 도착 94%·제주/도서 3,000원'
                    '·어린이제품 안전인증·품절 표기 없음 → 유지)'),
 'new-20261218-5': (' · 12/18 21:10 재확인(G마켓 13,430원 쿠폰가·기존가 59,600원(77%) 유지·페이퍼플레인키즈'
                    '·무료배송 한진택배·오늘출발 12/21(월) 출발 예정·12/22(화)까지 도착 93%·제주/도서 3,000원'
                    '·어린이제품 안전인증·품절 표기 없음 → 유지)'),
 'new-20261218-6': (' · 12/18 21:10 재확인(G마켓 42,830원 쿠폰가·기존가 61,000원(29%) 유지·롯데백화점'
                    '·블랙야크키즈 폴라 ABKSHW4907(180~240mm)·무료배송·12/21(월) 출발 예정·12/22(화)까지 도착 99%'
                    '·품절 표기 없음 → 유지)'),
 'new-20261217-c1': (' · 12/18 21:10 재확인(G마켓 9,300원 쿠폰가·기존가 41,300원(77%) 유지·페이퍼플레인키즈'
                     '·무료배송 한진택배·오늘출발 12/21(월) 출발 예정·12/22(화)까지 도착 94%·제주/도서 3,000원'
                     '·어린이제품 공급자적합성확인·품절 표기 없음 → 유지)'),
}
n_gm = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != 'G마켓':
        continue
    assert x['id'] in gm_notes, x['id']
    x['sourceNote'] += gm_notes[x['id']]
    x['checked'] = STAMP
    n_gm += 1
print('gm updated', n_gm)
assert n_gm == 4, n_gm

# ---- 4) 72시간 경과 확인 (현재 21:10 기준 addedAt <= 2026-12-15 21:10) ----
old = [x['id'] for x in d['deals'] if x.get('addedAt', '') <= '2026-12-15T21:10:00+09:00']
print('addedAt 72h+ :', old)
assert old == [], old
assert len(d['deals']) == 100

d['updatedAt'] = NOWISO

# ---- 5) lives: 21:04 기준 시작 지난 방송 제거 ----
cut = datetime.datetime(2026, 12, 18, 21, 4, tzinfo=KST)
removed_lives = [l for l in d['lives'] if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00') <= cut]
print('lives removed', [(l['id'], l['date'], l['time']) for l in removed_lives])
assert len(removed_lives) == 2, removed_lives
d['lives'] = [l for l in d['lives'] if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00') > cut]
assert len(d['lives']) == 167, len(d['lives'])
for l in d['lives']:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    assert dt > cut, (l['id'], l['date'], l['time'])
    assert '2026-12-18' <= l['date'] <= '2026-12-25', l['date']

# ---- 6) 보존 필드 확인 ----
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
ids=[x['id'] for x in d['deals']]; urls=[x['url'] for x in d['deals']]
print('dup deal ids', len(ids)-len(set(ids)), 'dup deal urls', len(urls)-len(set(urls)))
lids=[l['id'] for l in d['lives']]; lurls=[l['url'] for l in d['lives']]
print('dup live ids', len(lids)-len(set(lids)), 'dup live urls', len(lurls)-len(set(lurls)), 'no image', sum(1 for l in d['lives'] if not l.get('image')))
print('price>=was', sum(1 for x in d['deals'] if x.get('was') and x['price']>=x['was']))
