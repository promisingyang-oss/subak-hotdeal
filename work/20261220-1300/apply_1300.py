import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261220-1300'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1300_1220.json', encoding='utf-8'))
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

# ---- 72시간 규칙: addedAt 2026-12-17T13:08:00+09:00 1건 ----
EXPIRE_AT = datetime.datetime.fromisoformat('2026-12-17T13:08:00+09:00')
expired = [x for x in d['deals'] if datetime.datetime.fromisoformat(x['addedAt']) == EXPIRE_AT]
exp_ids = sorted(x['id'] for x in expired)
print('expired candidates:', exp_ids, 'elapsed_h', (now - EXPIRE_AT).total_seconds() / 3600)
assert exp_ids == ['new-20261217-c7'], exp_ids
IS_EXPIRED = (now - EXPIRE_AT).total_seconds() >= 72 * 3600
print('IS_EXPIRED', IS_EXPIRED, now.isoformat())

GM = {
 'new-20261220-a10': " · 12/20 {t} 재확인(web_fetch: G마켓 10,200원 쿠폰가·기존가 43,000원(76%) 유지(판매가 43,000원·판매자할인 -30,100원·스포츠 유아동 16% 할인쿠폰 -2,060원·[누구나] 빡세일 크리스마스선물 5% 쿠폰 -640원)·키즈꼬모·무료배송 롯데택배·12/22(화) 출발 예정·12/23(수)까지 도착 확률 91%·12/24(목) 98%·제주 3,000/도서산간 6,000·어린이제품 안전확인 CB014A1262-3001·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261220-a11': " · 12/20 {t} 재확인(web_fetch: G마켓 7,500원 쿠폰가·기존가 33,300원(77%) 유지·밀크마일·무료배송 CJ택배·12/22(화) 출발 예정·12/23(수)까지 도착 확률 93%·12/24(목) 98%·어린이제품 안전인증·상품평 0개·품절 표기 없음 → 유지)",
}

kept = 0
for x in sel:
    i = x['id']
    assert x['checked'] == '2026-12-20 11:12', (i, x['checked'])
    if x['source'] == '오늘의집':
        v = ver[i]
        assert str(v['status']) == '200', (i, v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        note = (' · 12/20 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    elif x['source'] == '29CM':
        r = v29[i]
        assert r.get('imp') and r.get('price_raw'), (i, r)
        live = int(r['price_raw'].replace(',', '').replace('원', '').strip())
        assert live == x['price'], (i, live, x['price'])
        strike = r.get('strike') or []
        reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x['was']
        assert reg == x['was'], (i, reg, x['was'])
        assert not r.get('soldout'), (i, r.get('soldout_ctx'))
        note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·품절 표기 없음) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    elif x['source'] == 'G마켓':
        assert i in GM, i
        note = GM[i].format(t=STAMP[11:])
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 25, kept
print('kept', kept)

if IS_EXPIRED:
    raise SystemExit('EXPIRED c7 -> replacement required at ' + now.strftime('%H:%M:%S'))

# 72시간 경과 전: c7 유지, checked 그대로
assert [x for x in d['deals'] if x['id'] == 'new-20261217-c7'][0]['checked'] == '2026-12-20 12:12'

# ---- 라이브: 지난 방송(<= now) 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(d['lives']) == 155, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past

for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

d['updatedAt'] = NOWISO

print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
