import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261220-1700'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1700_1220.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)

# ---- 72시간 규칙 ----
old = [(x['id'], x['addedAt']) for x in d['deals'] if datetime.datetime.fromisoformat(x['addedAt']) < now - datetime.timedelta(hours=72)]
print('older than 72h:', old)
assert old == [], old
oldest = min(x['addedAt'] for x in d['deals'])
print('oldest addedAt', oldest, 'elapsed_h', round((now - datetime.datetime.fromisoformat(oldest)).total_seconds() / 3600, 2))

# ---- G마켓 web_fetch observed values (2026-12-20 17시 회차) ----
GM = {
 'new-20261220-a10': ('10,200', '43,000', 76, '판매가 43,000원·판매자할인 -30,100원·스포츠 유아동 16% 할인쿠폰 -2,060원·[누구나] 빡세일 크리스마스선물 5% 쿠폰 -640원·키즈꼬모·무료배송 롯데택배·12/22(화) 출발 예정·12/23(수)까지 도착 확률 91%·12/24(목) 98%·12/26(토) 99%·제주 3,000/도서산간 6,000·어린이제품 안전확인 CB014A1262-3001·상품평 0개'),
 'new-20261220-a11': ('7,500', '33,300', 77, '밀크마일·무료배송 CJ택배·12/22(화) 출발 예정·12/23(수)까지 도착 확률 93%·12/24(목) 98%·12/26(토) 99%·어린이제품 안전인증·상품평 0개'),
}

kept = 0
for x in sel:
    i = x['id']
    assert x['checked'] == '2026-12-20 13:03', (i, x['checked'])
    src = x['source']
    if src == '오늘의집':
        v = ver[i]
        assert str(v['status']) == '200', (i, v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
        assert v['sold_word'] is False, (i, v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        note = (' · 12/20 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    elif src == '29CM':
        r = v29[i]
        assert r.get('imp') == 'chrome110', (i, r.get('imp'))
        live = int(r['price_raw'].replace(',', '').replace('원', '').strip())
        reg = int(r['strike'][0].replace(',', '').replace('원', '').strip())
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        assert r['soldout'] is False, (i, r)
        note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·품절 표기 없음) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    elif src == 'G마켓':
        p, w, dc, extra = GM[i]
        assert format(x['price'], ',') == p, (i, x['price'], p)
        assert format(x['was'], ',') == w, (i, x['was'], w)
        assert x['disc'] == dc, (i, x['disc'], dc)
        note = (' · 12/20 %s 재확인(web_fetch: G마켓 %s원 쿠폰가·기존가 %s원(%s%%) 유지·%s·품절 표기 없음) → 유지'
                % (STAMP[11:], p, w, dc, extra))
    else:
        raise AssertionError((i, src))
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 25, kept
print('kept', kept)

# ---- 라이브: 지난 방송 제거 (17:00 시작 포함), 신규 보충 없음 확인 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 1 and removed[0][0] == 'lv-20261220-1700', removed
assert len(d['lives']) == 154, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past

for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

d['updatedAt'] = NOWISO

# final checks
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
