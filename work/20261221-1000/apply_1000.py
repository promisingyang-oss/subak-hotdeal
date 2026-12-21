import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1000'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1000_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = json.load(open(W + '/verify29.json', encoding='utf-8'))
vc = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 10, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 21, '29CM': 2, 'G마켓': 2}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 07:10' for x in sel)

# ---- 72시간 규칙 ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [x['id'] for x in expired])
assert expired == [], [x['id'] for x in expired]
oldest = min(d['deals'], key=lambda x: x['addedAt'])
print('oldest addedAt', oldest['id'], oldest['addedAt'], round((now - datetime.datetime.fromisoformat(oldest['addedAt'])).total_seconds() / 3600, 2), 'h')

def num(s):
    return int(re.sub(r'[^0-9]', '', s))

# 기준값 확인: 교체 대상 3건의 변동 근거
byid = {x['id']: x for x in d['deals']}
a10 = byid['new-20261220-a10']; a11 = byid['new-20261220-a11']; a30 = byid['new-20261220-a30']
assert (a10['price'], a10['was'], a10['disc']) == (10200, 43000, 76)
assert (a11['price'], a11['was'], a11['disc']) == (7500, 33300, 77)
assert (a30['price'], a30['was'], a30['disc']) == (25900, 40000, 35)
v30 = ver['new-20261220-a30']
assert str(v30['status']) == '200' and v30['sold'] == 'false' and v30['buy'] == 'true' and v30['sold_word'] is False
assert int(v30['price']) == 29900 and int(v30['reg']) == 40000

# ---- 유지 22건 (오늘의집 20 · 29CM 2) ----
kept = 0
for x in sel:
    i = x['id']
    if i in ('new-20261220-a10', 'new-20261220-a11', 'new-20261220-a30'):
        continue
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
        assert r.get('soldout') is False, (i, r.get('soldout'))
        note = (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·isSoldOut false'
                '·상품 재고 ON_STOCK(frontItemStockStatus)·품절 표기 없음) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 22, kept
print('kept', kept)

# ---- 교체 3건 ----
# 1) new-20261220-a10 (G마켓, 키즈) 가격 인상 10,200 → 10,320원 → new-20261221-2 토토헤로스 (G마켓)
# G마켓 페이지 확인: 할인률 76%·기존가 39,600원·쿠폰가 9,290원·무료배송 한진택배
gm_price = 9290; gm_was = 39600
assert int((gm_was - gm_price) / gm_was * 100) == 76  # G마켓 표기 할인률(버림)
new2 = {
 'id': 'new-20261221-2',
 'name': '(10%+8%) 토토헤로스 SALE 크리스마스전에준비하는특별쇼핑/기모맨투맨/경량점퍼/상하복/보아점 겨울혜택가',
 'brand': '토토헤로스',
 'price': gm_price,
 'was': gm_was,
 'disc': 76,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '39,600 → 9,290원(쿠폰가·76%) · 무료배송(한진택배, 제주 3,000/도서산간 5,000) · 12/22(화) 출발 예정 · 12/23(수) 도착 88% · 공식 토토헤로스 · 검색 카드 상품평 845·구매 1만+',
 'source': 'G마켓',
 'sourceNote': ('2026-12-21 %s G마켓 상품 페이지 확인(web_fetch) · 기존가 39,600원·할인률 76%%·쿠폰가 9,290원'
                ' · 공식 토토헤로스(기모맨투맨·경량점퍼·상하복·보아점 겨울혜택가)'
                ' · 무료배송(한진택배, 제주 3,000/도서산간 5,000)'
                ' · 12/22(화) 출발 예정·12/23(수) 도착 88%%·12/24(목) 96%%·12/26(토) 96%%'
                ' · 이미지 gdimg.gmarket.co.kr/3202819031/still/1000 HTTP 200·1000×1000 JPEG(640px 이상)'
                ' · 교체 사유: 가격 인상(10,200→10,320원, 유아동 할인쿠폰 16%%→20%%로 변경)한 키즈꼬모 모음 특가(new-20261220-a10)를 내려 같은 키즈 카테고리 새 특가로 대체 등록' % STAMP[11:]),
 'checked': STAMP,
 'url': 'https://item.gmarket.co.kr/Item?goodscode=3202819031',
 'refUrl': '',
 'note': '토토헤로스 연말 특가전(기모맨투맨·경량점퍼·상하복·보아점). 쿠폰가 9,290원, 무료배송, 상품평 845.',
 'ages': ['kids'],
 'cat': '키즈',
 'emoji': '🧥',
 'image': 'https://gdimg.gmarket.co.kr/3202819031/still/1000',
 'addedAt': NOWISO,
}

# 2) new-20261220-a11 (G마켓, 키즈) 품절(SOLD OUT) → new-20261221-3 오늘의집 3797088 잠옷
d380 = vc['3797088']
d303 = vc['3035734']
assert d380['status'] == 200 and d380['isSoldOut'] is False and d380['isBuyable'] is True
assert d380['price'] == 23900 and d380['was'] == 45000 and d380['disc'] == 46, d380
assert d380['img_status'] == 200 and min(d380['img_size']) >= 640
assert d380['isFreeDelivery'] is True and d380['soldout_word'] is False
assert d380['name'] == '아동 주니어 수면 잠옷 파자마 극세사 잠옷 실내복' and d380['brand'] == '베이비'
new3 = {
 'id': 'new-20261221-3',
 'name': '아동 주니어 수면 잠옷 파자마 극세사 잠옷 실내복',
 'brand': '베이비',
 'price': 23900,
 'was': 45000,
 'disc': 46,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '45,000 → 23,900원(46%) · 무료배송(제주/도서산간 5,000원) · 베이지 120/130/140 외 15개 옵션 · 내일(화) 이내 도착 예정 · 리뷰 3(5.0)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 45,000원 → 23,900원(46%%)'
                ' · 아동 주니어 극세사 수면 잠옷·실내복(베이지 120/130/140 외 15개 옵션)'
                ' · 무료배송(제주/도서산간 5,000원) · 내일(화) 이내 도착 예정'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 3'
                ' · 이미지 og:image HTTP 200·1000×1000(640px 이상)'
                ' · 교체 사유: 품절(SOLD OUT)된 밀크마일 겨울 세일페스타 홀리데이룩 특가 모음(new-20261220-a11)을 내려 같은 키즈 카테고리 새 특가로 대체 등록' % STAMP[11:]),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/3797088',
 'refUrl': '',
 'note': '아동 주니어 극세사 수면 잠옷·실내복(베이지 120~140 외 15개 옵션). 46% 할인 23,900원, 무료배송, 리뷰 3(5.0).',
 'ages': ['kids'],
 'cat': '키즈',
 'emoji': '🌙',
 'image': d380['og_image'],
 'addedAt': NOWISO,
}

# 3) new-20261220-a30 (오늘의집, 유아용품) 가격 인상 25,900 → 29,900원 → new-20261221-4 백색소음기
assert d303['status'] == 200 and d303['isSoldOut'] is False and d303['isBuyable'] is True
assert d303['price'] == 24900 and d303['was'] == 49000 and d303['disc'] == 49, d303
assert d303['img_status'] == 200 and min(d303['img_size']) >= 640
assert d303['isFreeDelivery'] is True and d303['soldout_word'] is False
assert d303['isDepartureToday'] is True and d303['expPct'] == 95 and d303['expDate'] == '12/23(수)'
new4 = {
 'id': 'new-20261221-4',
 'name': '신생아 백색소음기 수면 꿀잠 수유등 아기용품 출산선물 화이트노이즈',
 'brand': '휴비딕',
 'price': 24900,
 'was': 49000,
 'disc': 49,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '49,000 → 24,900원(49%) · 무료배송(제주/도서산간 4,000원) · 휴비베이비 백색소음기 HWN-100(95×45mm·210g) · 평일 14:00까지 결제 시 오늘출발 · 12/23(수) 이내 도착 95% · 리뷰 95(4.9)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 49,000원 → 24,900원(49%%)'
                ' · 휴비베이비 백색소음기 HWN-100(95×45mm·210g·2024.08 출시)'
                ' · 무료배송(제주/도서산간 4,000원) · 평일 14:00까지 결제 시 오늘출발·12/23(수) 이내 도착 95%%'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.9·리뷰 95'
                ' · 이미지 og:image HTTP 1000×1000(640px 이상)'
                ' · 교체 사유: 가격 인상(25,900→29,900원, 할인율 35%%→25%%)한 도노 맘마존 케이크 이유식 흡착식판+볼 세트(new-20261220-a30)를 내려 같은 유아용품 카테고리 새 특가로 대체 등록' % STAMP[11:]),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/3035734',
 'refUrl': '',
 'note': '휴비베이비 백색소음기 HWN-100(수면·수유등). 49% 할인 24,900원, 무료배송, 리뷰 95(4.9).',
 'ages': ['infant'],
 'cat': '유아용품',
 'emoji': '🔊',
 'image': d303['og_image'],
 'addedAt': NOWISO,
}

replacements = {'new-20261220-a10': new2, 'new-20261220-a11': new3, 'new-20261220-a30': new4}
for old_id, new in replacements.items():
    idx = [k for k, x in enumerate(d['deals']) if x['id'] == old_id]
    assert len(idx) == 1, old_id
    d['deals'][idx[0]] = new

# ---- 라이브: 지난 방송 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), sorted(removed))
assert sorted(r[0] for r in removed) == sorted([
    'lv-20261221-1001', 'lv-20261221-2084215', 'lv-20261221-2116712', 'lv-20261221-2123500',
    'lv-20261221-2128032', 'lv-20261221-5', 'lv-20261221-2089570', 'lv-20261221-1002']), removed
assert len(d['lives']) == 144, len(d['lives'])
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
