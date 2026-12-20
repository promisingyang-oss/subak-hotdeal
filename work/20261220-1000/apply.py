import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261220-1000'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1000_1220.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
OLD = '2026-12-20 07:13'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-20' and now.hour == 10, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)
GM = {
 'new-20261218-4': " · 12/20 %s 재확인(web_fetch: G마켓 20,930원 쿠폰가·기존가 93,000원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261218-5': " · 12/20 %s 재확인(web_fetch: G마켓 13,430원 쿠폰가·기존가 59,600원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261218-6': " · 12/20 %s 재확인(web_fetch: G마켓 42,830원 쿠폰가·기존가 61,000원(29%%) 유지(판매가 61,000원·판매자할인 -13,420원·[12월] 온라인몰 10%% 할인쿠폰 -4,750원)·롯데백화점·블랙야크키즈 폴라 ABKSHW4907(180~240mm)·무료배송·12/22(화) 출발 예정·12/23(수)까지 도착 확률 99%%·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261218-2': " · 12/20 %s 재확인(web_fetch: G마켓 24,570원 쿠폰가·기존가 40,900원(39%%) 유지·파파스토이·무료배송 롯데택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 99%%·제주도 3,000원/도서산간 5,000원·어린이제품 안전인증·상품평 1·구매 5·품절 표기 없음 → 유지)",
 'new-20261218-3': " · 12/20 %s 재확인(web_fetch: G마켓 14,750원 쿠폰가·기존가 16,390원(10%%) 유지·공식 방그레·무료배송 롯데택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 90%%·제주도/도서산간 5,000원·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261217-c1': " · 12/20 %s 재확인(web_fetch: G마켓 9,300원 쿠폰가·기존가 41,300원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 95%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 공급자적합성확인·상품평 0개·품절 표기 없음 → 유지)",
}

n = 0
for x in sel:
    assert x['checked'] == OLD, x['id']
    if x['source'] == '오늘의집':
        v = ver[x['id']]
        assert str(v['status']) == '200', (x['id'], v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (x['id'], live, x['price'])
        if x['was'] is not None:
            assert reg == x['was'], (x['id'], reg, x['was'])
            disc = x['disc']
            assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg - live) / reg * 100)
            note = (' · 12/20 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                    '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
        else:
            assert reg == live, (x['id'], reg)
            note = (' · 12/20 %s 재확인(오늘의집 %s원(정가 동일·할인 없음) 유지·재고 있음(isSoldOut false)'
                    '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                    % (STAMP[11:], format(live, ','), v['rev']))
    elif x['source'] == '29CM':
        r = v29[x['id']]
        assert r.get('imp') and r.get('price_raw'), (x['id'], r)
        live = int(r['price_raw'].replace(',', '').replace('원', '').strip())
        assert live == x['price'], (x['id'], live, x['price'])
        strike = r.get('strike') or []
        reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x['was']
        assert reg == x['was'], (x['id'], reg, x['was'])
        if x['id'] == 'new-20261217-a5':
            note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·일부 사이즈 일시품절(90·150), '
                    '100~140 판매중·상품 판매중) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
        else:
            assert not r.get('soldout'), (x['id'], r.get('soldout_ctx'))
            note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·품절 표기 없음) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    elif x['source'] == 'G마켓':
        assert x['id'] in GM, x['id']
        note = GM[x['id']] % STAMP[11:]
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    n += 1
print('kept', n)
assert n == 25, n

# ---- 라이브: 지난 방송(<= now) 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 1 and removed[0][0] == 'lv-20261220-1000', removed
# 신규 방송 없음 (캘린더 미등록 집합 07·08·09시 회차와 동일, 해당 없음)
assert len(d['lives']) == 160, len(d['lives'])

# ---- 보존 필드 확인 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

# ---- 72시간 경과 확인 ----
expired = []
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    age = (now - a).total_seconds() / 3600
    if age >= 72:
        expired.append((x['id'], x['addedAt'], round(age, 2)))
print('expired >=72h:', expired)
# 처리 시점(now)이 10:08 이전이면 72시간 미도래 → new-20261217-2 유지하고 다음(11시) 회차에 넘김
assert expired == [], expired
oldest = sorted((datetime.datetime.fromisoformat(x['addedAt']), x['id']) for x in d['deals'])[:2]
print('oldest addedAt:', [(i, a.strftime('%Y-%m-%d %H:%M'), round((now-a).total_seconds()/3600,3)) for a, i in oldest])

d['updatedAt'] = NOWISO

deals = d['deals']
assert len(deals) == 100
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert all(x['image'] for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
for x in deals:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    assert (now - a).total_seconds() / 3600 < 72, (x['id'], x['addedAt'])
print('checked dist:', dict(sorted(Counter(x['checked'] for x in deals).items())))
print('cats:', dict(Counter(x['cat'] for x in deals)))
print('sources:', dict(Counter(x['source'] for x in deals)))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('past lives remaining:', len([l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]))
print('--- kept detail')
for x in sorted(sel, key=lambda z: (z['cat'], z['id'])):
    print(' ', x['id'], x['source'], x['cat'], x['price'], x['was'], x['disc'], x['name'][:40], '| rev', ver.get(x['id'],{}).get('rev'))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
