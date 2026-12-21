import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-0900'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0900_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = json.load(open(W + '/verify29.json', encoding='utf-8'))
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 9, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 24, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 12, '29CM': 7, 'G마켓': 5}

# ---- 72시간 규칙 ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
exp_ids = [x['id'] for x in expired]
print('expired >=72h:', exp_ids)
assert exp_ids == ['new-20261218-1'], exp_ids
exp_item = expired[0]
assert exp_item['cat'] == '키즈' and exp_item['source'] == '오늘의집'
print('elapsed_h', round((now - datetime.datetime.fromisoformat(exp_item['addedAt'])).total_seconds() / 3600, 2))

def num(s):
    return int(re.sub(r'[^0-9]', '', s))

# G마켓 재확인 근거 (web_fetch 2026-12-21 09:0x)
GM = {
 'new-20261218-4': '무료배송 한진택배·오늘출발 오후 4시 전 주문 시·12/22(화) 94%·12/23(수) 99%·12/24(목) 99%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음',
 'new-20261218-5': '무료배송 한진택배·오늘출발 오후 4시 전 주문 시·12/22(화) 93%·12/23(수) 99%·12/24(목) 99%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음',
 'new-20261218-6': '판매가 61,000원·판매자할인 -13,420원·[12월] 온라인몰 10% 할인쿠폰 -4,750원 → 42,830원·무료배송·12/22(화) 출발 예정·12/23(수) 99%·30일 내 최저가·상품평 0개·품절 표기 없음',
 'new-20261218-2': '옵션 01 엘리펀트 유아욕조 24,570원·옵션 02 베이블퓨어리 16,060원·무료배송 롯데택배·오늘출발 오후 2시 전 주문 시·12/22(화) 81%·12/23(수) 94%·12/24(목) 99%·제주도 3,000원/도서산간 5,000원·KC 어린이제품 안전인증·원산지 중국·상품평 1·구매 5·품절 표기 없음',
 'new-20261218-3': '판매가 16,390원·[누구나] 빡세일 마트 5% 쿠폰 -820원·[누구나] 빡세일 크리스마스선물 5% 쿠폰 -820원 → 14,750원·무료배송 롯데택배·오늘출발 오후 4시 전 주문 시·12/22(화) 90%·12/23(수) 99%·12/24(목) 99%·제주도/도서산간 5,000원·상품평 0개·품절 표기 없음',
}
# 29CM 옵션 재고 상태 (저장 HTML 재확인)
OPT29 = {
 'new-20261220-a1': ('옵션 7개(사이즈 90~150) 모두 ON_STOCK·품절 표기 없음', False),
 'new-20261220-a2': ('옵션 4개(모스/120~150) 모두 ON_STOCK·품절 표기 없음', False),
 'new-20261220-a3': ('상품 재고 ON_STOCK(frontItemStockStatus)·품절 표기 없음', False),
 'new-20261220-a4': ('옵션 10개(네이비·코코아/120~160) 모두 ON_STOCK·품절 표기 없음', False),
 'new-20261220-a5': ('일부 옵션 1개만 일시품절(사이즈 190 SOLD_OUT·나머지 5개 200~240 ON_STOCK)·상품 판매중', True),
 'new-20261220-a6': ('옵션 4개(사이즈 70~85) 모두 ON_STOCK·품절 표기 없음', False),
 'new-20261220-a7': ('옵션 5개(사이즈 100~140) 모두 ON_STOCK·품절 표기 없음', False),
}

kept = 0
for x in sel:
    i = x['id']
    assert x['checked'] == '2026-12-21 00:05', (i, x['checked'])
    if x['source'] == '오늘의집':
        v = ver[i]
        assert str(v['status']) == '200', (i, v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
        assert v['sold_word'] is False, (i, v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        note = (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    elif x['source'] == '29CM':
        r = next(z for z in ver29 if z['id'] == i)
        assert r.get('imp') == 'chrome110', (i, r)
        live = num(r['price_raw']); reg = num(r['strike'][0])
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        ctx, has_soldout = OPT29[i]
        assert bool(r.get('soldout')) is has_soldout, (i, r.get('soldout'))
        note = (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·%s) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], ctx))
    elif x['source'] == 'G마켓':
        g = GM[i]
        assert x['price'] in (20930, 13430, 42830, 24570, 14750), (i, x['price'])
        if '%' in g and '→' in g:
            assert format(x['price'], ',') + '원' in g, (i, g)
        note = (' · 12/21 %s 재확인(web_fetch: G마켓 %s원 쿠폰가·기존가 %s원(%s%%) 유지·%s) → 유지'
                % (STAMP[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], g))
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 24, kept
print('kept', kept)

# ---- 72시간 경과 1건 교체 (new-20261218-1 → new-20261221-1, 키즈) ----
det = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))['3250678']
imgchk = json.load(open(W + '/imgcheck.json', encoding='utf-8'))['3250678']
assert str(det['status']) == '200' and det['isSoldOut'] is False and det['isBuyable'] is True, det
assert det['price'] == 20500 and det['was'] == 45900 and det['disc'] == 55, det
assert det['reviewAvg'] in ('4.9', 4.9) and det['reviewCount'] == 299, det
assert det['isFreeDelivery'] is True and det['isDepartureToday'] is True, det
assert imgchk['ok'] is True and imgchk['w'] >= 640 and imgchk['h'] >= 640, imgchk
NEW_IMAGE = 'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-567472991256576.jpg?w=1200'
assert NEW_IMAGE == imgchk['url']

new_deal = {
 'id': 'new-20261221-1',
 'name': '누볼라 23g 초경량 호텔 키즈 욕실화 슬리퍼 5컬러',
 'brand': '디어커스',
 'price': 20500,
 'was': 45900,
 'disc': 55,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '45,900 → 20,500원(55%) · 무료배송(제주/도서산간 5,000원) · 170mm/200mm 2사이즈·5컬러 · 평일 13:00까지 결제 시 오늘출발 · 12/23(수) 이내 도착 79% · 리뷰 299(4.9)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 45,900원 → 20,500원(55%%) · 170mm/200mm 키즈 사이즈 5컬러(화이트·블랙·딥그린·핑크·[단독]버터) · 무료배송(일반택배, 제주/도서산간 5,000원) · 평일 13:00까지 결제 시 오늘출발·12/23(수) 이내 도착 79%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.9·리뷰 299 · 어린이제품 공급자적합성확인대상 · 교체 사유: addedAt 72시간 경과(2026-12-18 08:13)한 아동 거실 슬리퍼(new-20261218-1)를 내려 같은 키즈 카테고리 새 특가로 대체 등록' % STAMP[11:]),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/3250678',
 'refUrl': '',
 'note': '23g 초경량 호텔 키즈 욕실화 슬리퍼(170·200mm, 5컬러). 55% 할인 20,500원, 리뷰 299(4.9).',
 'ages': ['toddler', 'kids'],
 'cat': '키즈',
 'emoji': '🥿',
 'image': NEW_IMAGE,
 'addedAt': NOWISO,
}
# in-place 교체 (순서 유지)
idx = [k for k, x in enumerate(d['deals']) if x['id'] == 'new-20261218-1']
assert len(idx) == 1
d['deals'][idx[0]] = new_deal

# ---- 라이브: 지난 방송 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert sorted(r[0] for r in removed) == sorted(['lv-20261221-62378', 'lv-20261221-831', 'lv-20261221-832']), removed
assert len(d['lives']) == 152, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past
assert all('2026-12-21' <= l['date'] <= '2026-12-28' for l in d['lives'])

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
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
