import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261220-1200'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1200_1220.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-20' and now.hour == 12, now
assert now >= datetime.datetime(2026, 12, 20, 12, 12, tzinfo=KST), now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)

# ---- 72시간 경과 5건 (addedAt 2026-12-17T12:12:00+09:00) 확인 ----
EXPIRE_AT = datetime.datetime.fromisoformat('2026-12-17T12:12:00+09:00')
expired = [x for x in d['deals'] if datetime.datetime.fromisoformat(x['addedAt']) == EXPIRE_AT]
exp_ids = sorted(x['id'] for x in expired)
print('expired 5:', exp_ids, [(x['id'], x['cat']) for x in expired])
assert exp_ids == ['new-20261217-c1', 'new-20261217-c3', 'new-20261217-c4', 'new-20261217-c5', 'new-20261217-c6'], exp_ids
assert all((now - EXPIRE_AT).total_seconds() >= 72 * 3600 for _ in [0])

# ---- 유지 20건 확인 (오늘의집 8 · 29CM 7 · G마켓 5) ----
GM = {
 'new-20261218-4': " · 12/20 %s 재확인(web_fetch: G마켓 20,930원 쿠폰가·기존가 93,000원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261218-5': " · 12/20 %s 재확인(web_fetch: G마켓 13,430원 쿠폰가·기존가 59,600원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261218-6': " · 12/20 %s 재확인(web_fetch: G마켓 42,830원 쿠폰가·기존가 61,000원(29%%) 유지(판매가 61,000원·판매자할인 -13,420원·[12월] 온라인몰 10%% 할인쿠폰 -4,750원)·롯데백화점·블랙야크키즈 폴라 ABKSHW4907(180~240mm)·무료배송·12/22(화) 출발 예정·12/23(수)까지 도착 확률 99%%·상품평 0개·품절 표기 없음 → 유지)",
 'new-20261218-2': " · 12/20 %s 재확인(web_fetch: G마켓 24,570원 쿠폰가·기존가 40,900원(39%%) 유지·파파스토이·무료배송 롯데택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 99%%·제주도 3,000원/도서산간 5,000원·어린이제품 안전인증·상품평 1·구매 5·품절 표기 없음 → 유지)",
 'new-20261218-3': " · 12/20 %s 재확인(web_fetch: G마켓 14,750원 쿠폰가·기존가 16,390원(10%%) 유지·공식 방그레·무료배송 롯데택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 90%%·제주도/도서산간 5,000원·상품평 0개·품절 표기 없음 → 유지)",
}
KEEP_29_NOTE = {
 'new-20261220-a5': ' · 일부 사이즈 일시품절(190), 200~240 판매중·상품 판매중',
 'new-20261220-a7': ' · 일부 사이즈 일시품절(130), 100~120·140 판매중·상품 판매중',
}
kept = 0
for x in sel:
    if x['id'] in exp_ids:
        continue
    i = x['id']
    if x['source'] == '오늘의집':
        assert x['checked'] in ('2026-12-20 10:07',), (i, x['checked'])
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
        assert x['checked'] == '2026-12-20 11:12', (i, x['checked'])
        r = v29[i]
        assert r.get('imp') and r.get('price_raw'), (i, r)
        live = int(r['price_raw'].replace(',', '').replace('원', '').strip())
        assert live == x['price'], (i, live, x['price'])
        strike = r.get('strike') or []
        reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x['was']
        assert reg == x['was'], (i, reg, x['was'])
        if i in KEEP_29_NOTE:
            assert r.get('soldout') is True, i
            note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지%s) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], KEEP_29_NOTE[i]))
        else:
            assert not r.get('soldout'), (i, r.get('soldout_ctx'))
            note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·품절 표기 없음) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    elif x['source'] == 'G마켓':
        assert x['checked'] == '2026-12-20 10:07', (i, x['checked'])
        assert i in GM, i
        note = GM[i] % STAMP[11:]
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 20, kept
print('kept', kept)

# ---- 72시간 경과 5건을 같은 카테고리 새 특가로 교체 ----
NEW_DEALS = [
 {
  'id': 'new-20261220-c1',
  'name': '테지움 테디베어 레몬캔디 피치기모 아동 상하의 세트',
  'brand': '티세르',
  'price': 29900, 'was': 62500, 'disc': 52,
  'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
  'badges': ['조건부 무료배송'],
  'condition': '62,500 → 29,900원(52%) · 배송비 3,000원(7만원 이상 무료배송) · 제주/도서 6,000원 추가 · 지금 주문 시 12/23(수) 이내 도착 95% · 리뷰 6(5.0) · 사이즈 90~130',
  'source': '오늘의집',
  'sourceNote': '2026-12-20 %s 오늘의집 상품 페이지 확인 · 정가 62,500원 → 29,900원(52%%) · 배송비 3,000원(70,000원 이상 무료배송, 제주/도서산간 6,000원) · 지금 주문 시 12/23(수) 이내 도착 95%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 6 · 사이즈 90~130 · 교체 사유: addedAt 72시간 경과(2026-12-17 12:12) 상품 대체 등록' % STAMP[11:],
  'checked': STAMP,
  'url': 'https://store.ohou.se/goods/4005485',
  'refUrl': '',
  'note': '티세르 테지움 테디베어 피치기모 아동 상하의 세트. 52% 할인 29,900원, 리뷰 6(5.0).',
  'ages': ['kids'],
  'cat': '키즈',
  'emoji': '👕',
  'image': 'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-482184971264000.jpg?w=1200',
  'addedAt': NOWISO,
 },
 {
  'id': 'new-20261220-c2',
  'name': '윈저 홀리데이 스트라이프 긴팔 잠옷 세트 어린이 파자마 아동 홈웨어 2color',
  'brand': '오셀픽',
  'price': 23900, 'was': 48900, 'disc': 51,
  'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
  'badges': ['조건부 무료배송'],
  'condition': '48,900 → 23,900원(51%) · 배송비 3,000원(5만원 이상 무료배송) · 제주/도서 3,000원 추가 · 지금 주문 시 · 2~12세 권장(90~150) · 2color · 리뷰 없음',
  'source': '오늘의집',
  'sourceNote': '2026-12-20 %s 오늘의집 상품 페이지 확인 · 정가 48,900원 → 23,900원(51%%) · 배송비 3,000원(50,000원 이상 무료배송, 제주/도서산간 3,000원) · 지금 주문 시 · 사용연령 2세 이상~12세 이하 권장(사이즈 90~150, 아이보리·버건디 2color) · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 리뷰 0 · 교체 사유: addedAt 72시간 경과(2026-12-17 12:12) 상품 대체 등록' % STAMP[11:],
  'checked': STAMP,
  'url': 'https://store.ohou.se/goods/4358300',
  'refUrl': '',
  'note': '오셀픽 윈저 홀리데이 스트라이프 긴팔 잠옷 세트(아동 2~12세, 2color). 51% 할인 23,900원.',
  'ages': ['kids'],
  'cat': '키즈',
  'emoji': '🌙',
  'image': 'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-571430890225728.jpg?w=1200',
  'addedAt': NOWISO,
 },
 {
  'id': 'new-20261220-c3',
  'name': '우다다 롤매트 층간소음매트 PVC 거실 복도 아기 유아 놀이방',
  'brand': '티지오매트',
  'price': 10900, 'was': 21800, 'disc': 50,
  'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
  'badges': ['무료배송'],
  'condition': '21,800 → 10,900원(50%) · 무료배송(제주/도서산간 20,000원) · 12/24(목) 이내 도착 92% · 리뷰 688(4.8) · 두께 1.4~3.4cm·폭 110~150cm 옵션',
  'source': '오늘의집',
  'sourceNote': '2026-12-20 %s 오늘의집 상품 페이지 확인 · 정가 21,800원 → 10,900원(50%%) · 무료배송(일반택배, 제주/도서산간 20,000원) · 12/24(목) 이내 도착 92%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.8·리뷰 688 · 교체 사유: addedAt 72시간 경과(2026-12-17 12:12) 상품 대체 등록' % STAMP[11:],
  'checked': STAMP,
  'url': 'https://store.ohou.se/goods/1173555',
  'refUrl': '',
  'note': '티지오매트 우다다 롤매트(층간소음 PVC 매트, 두께 1.4~3.4cm·폭 110~150cm 옵션). 50% 할인 10,900원, 리뷰 688(4.8).',
  'ages': ['infant', 'toddler'],
  'cat': '유아용품',
  'emoji': '🛏️',
  'image': 'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-571422888202240.jpg?w=1200',
  'addedAt': NOWISO,
 },
 {
  'id': 'new-20261220-c4',
  'name': '제주직송 조생 노지감귤 9kg 외 감귤 만감류',
  'brand': '식식한상',
  'price': 8900, 'was': 83900, 'disc': 89,
  'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
  'badges': ['무료배송'],
  'condition': '83,900 → 8,900원(89%) · 무료배송(제주/도서산간 5,000원) · 4.5kg·9kg 중량/사이즈 선택(최저가 옵션 기준) · 리뷰 43(4.6)',
  'source': '오늘의집',
  'sourceNote': '2026-12-20 %s 오늘의집 상품 페이지 확인 · 정가 83,900원 → 8,900원(89%%) · 무료배송(일반택배, 제주/도서산간 5,000원) · 옵션: 노지감귤 4.5kg 중대과/중과/로얄과, 9kg 대과(최저가 옵션 표시가 8,900원) · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.6·리뷰 43 · 산지직송 제주 감귤 · 교체 사유: addedAt 72시간 경과(2026-12-17 12:12) 상품 대체 등록' % STAMP[11:],
  'checked': STAMP,
  'url': 'https://store.ohou.se/goods/3794862',
  'refUrl': '',
  'note': '식식한상 제주직송 조생 노지감귤(4.5kg·9kg 옵션). 89% 할인 최저가 옵션 8,900원, 리뷰 43(4.6).',
  'ages': ['family', 'kids'],
  'cat': '과일·채소',
  'emoji': '🍊',
  'image': 'https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/20768894/1761280423409.jpg?w=1200',
  'addedAt': NOWISO,
 },
 {
  'id': 'new-20261220-c5',
  'name': '국내제조 슈퍼 찐콩이 60gx10개입 삶은 병아리콩 단백질 간식',
  'brand': '순수본가',
  'price': 13900, 'was': 22900, 'disc': 39,
  'unitLabel': '100g당', 'unitValue': 2317, 'unitBase': 600, 'unitWord': 'g',
  'badges': ['무료배송'],
  'condition': '22,900 → 13,900원(39%) · 무료배송(제주/도서산간 8,000원) · 60g×10개입(600g) · 100g당 2,317원 · 리뷰 13(4.7)',
  'source': '오늘의집',
  'sourceNote': '2026-12-20 %s 오늘의집 상품 페이지 확인 · 정가 22,900원 → 13,900원(39%%) · 60g×10개입(600g) · 100g당 2,317원 · 무료배송(일반택배, 제주/도서산간 8,000원) · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.7·리뷰 13 · 교체 사유: addedAt 72시간 경과(2026-12-17 12:12) 상품 대체 등록' % STAMP[11:],
  'checked': STAMP,
  'url': 'https://store.ohou.se/goods/4048355',
  'refUrl': '',
  'note': '순수본가 국내제조 슈퍼 찐콩이(삶은 병아리콩) 60g×10개입. 39% 할인 13,900원, 100g당 2,317원, 리뷰 13(4.7).',
  'ages': ['toddler', 'kids'],
  'cat': '간식',
  'emoji': '🫘',
  'image': 'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-492421340057664.png?w=1200',
  'addedAt': NOWISO,
 },
]
assert len(NEW_DEALS) == 5
# 카테고리 매핑: 제거되는 5건의 카테고리와 새 5건 카테고리 일치 확인
old_cats = {x['id']: x['cat'] for x in expired}
assert old_cats['new-20261217-c1'] == NEW_DEALS[0]['cat'] == '키즈'
assert old_cats['new-20261217-c3'] == NEW_DEALS[1]['cat'] == '키즈'
assert old_cats['new-20261217-c4'] == NEW_DEALS[2]['cat'] == '유아용품'
assert old_cats['new-20261217-c5'] == NEW_DEALS[3]['cat'] == '과일·채소'
assert old_cats['new-20261217-c6'] == NEW_DEALS[4]['cat'] == '간식'

# in-place 교체 (순서 유지)
new_map = {o['id']: n for o, n in zip(expired, NEW_DEALS)}
for idx, x in enumerate(d['deals']):
    if x['id'] in new_map:
        d['deals'][idx] = new_map[x['id']]
assert len(d['deals']) == 100

# 새 5건 검증 (검증 데이터와 대조)
det = json.load(open(W + '/final5_details.json', encoding='utf-8'))
gmap = {'new-20261220-c1': '4005485', 'new-20261220-c2': '4358300', 'new-20261220-c3': '1173555',
        'new-20261220-c4': '3794862', 'new-20261220-c5': '4048355'}
imgchk = json.load(open(W + '/imgcheck.json', encoding='utf-8'))
for n in NEW_DEALS:
    g = gmap[n['id']]
    r = det[g]
    assert str(r['status']) == '200' and r['isSoldOut'] is False and r['isBuyable'] is True, (g, r)
    assert int(r['price']) == n['price'] and int(r['listPrice']) == n['was'], (g, r['price'], r['listPrice'], n['price'], n['was'])
    assert int((n['was'] - n['price']) / n['was'] * 100) == n['disc'], (g, n['disc'])
    assert r['ogimg'] == n['image'], (g, r['ogimg'], n['image'])
    assert imgchk[g]['ok'] is True, (g, imgchk[g])
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    assert (now - a).total_seconds() / 3600 < 72, (x['id'], x['addedAt'])

# ---- 라이브: 지난 방송(<= now) 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert sorted(r[0] for r in removed) == sorted(['lv-20261220-1131', 'lv-20261220-1132', 'lv-20261220-62771', 'lv-20261220-2']), removed
assert len(d['lives']) == 155, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past

# ---- 보존 필드 확인 ----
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
