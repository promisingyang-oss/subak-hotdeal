import json, re

W = '/workspace/subak-hotdeal/work/20261218-1605'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
OLD = '2026-12-18 12:10'
STAMP = '2026-12-18 16:10'
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

# ---- 1) deals: 오늘의집 18건 재확인 ----
n_up = 0
for x in list(d['deals']):
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live)
    assert (reg == x['was']) if x.get('was') else (reg == live), (x['id'], reg, x.get('was'))
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    if x.get('was'):
        disc = x['disc']
        assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc)
        x['sourceNote'] += (' · 12/18 16:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                            % (format(live, ','), format(reg, ','), disc, v['rev']))
    else:
        x['sourceNote'] += (' · 12/18 16:10 재확인(오늘의집 %s원 유지·재고 있음(isSoldOut false)'
                            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                            % (format(live, ','), v['rev']))
    x['checked'] = STAMP
    n_up += 1
print('ohou updated', n_up)
assert n_up == 18, n_up

# ---- 2) deals: G마켓 7건 (web_fetch 확인) ----
gm = {
 'new-20261218-2': (' · 12/18 16:10 재확인(G마켓 24,570원 쿠폰가·기존가 40,900원(39%) 유지·무료배송 롯데택배'
                    '·오늘출발 마감으로 내일출발 예정·12/22(화) 도착 66%·상품평 1·구매 5·KC 안전인증 → 유지)',
                    '40,900 → 24,570원(쿠폰가·39%) · 무료배송(롯데택배) · 오늘출발 마감으로 내일출발 예정 · 12/22(화) 도착 66% · KC 안전인증'),
 'new-20261218-3': (' · 12/18 16:10 재확인(G마켓 14,750원 쿠폰가·기존가 16,390원(10%) 유지·방그레 공식·무료배송 롯데택배'
                    '·오늘출발 12/21(월) 출발 예정·12/22(화) 도착 90%·품절 표기 없음 → 유지)',
                    '16,390 → 14,750원(쿠폰가·10%) · 100매×20팩(2,000매)·1매당 7원 · 무료배송(롯데택배) · 12/21(월) 출발 예정 · 12/22(화) 도착 90%'),
 'new-20261217-a19': (' · 12/18 16:10 재확인(G마켓 6,720원 쿠폰가·기존가 25,700원(73%) 유지·무료배송 한진택배'
                      '·오늘출발 12/21(월) 출발 예정·12/22(화) 도착 90%·3개 이상 사면 개당 100원 할인 → 유지)',
                      '25,700 → 6,720원(쿠폰가·73%) · 무료배송(한진) · 12/21(월) 출발 예정 · 12/22(화) 도착 90% · 상품평 2,702 · 구매 6만+'),
 'new-20261217-a21': (' · 12/18 16:10 재확인(G마켓 9,900원 할인가·기존가 13,000원(23%) 유지·1+1 행사(1개 사면 1개 더)'
                      '·2개 이상 사면 개당 500원 할인·배송비 2,700원 롯데택배·12/21(월) 출발 예정 → 유지)', None),
 'new-20261217-a22': (' · 12/18 16:10 재확인(G마켓 19,410원 쿠폰가·기존가 29,850원(34%) 유지·공식 바이시유 스타배송'
                      '·170~210mm·상품평 3·품절 표기 없음 → 유지)', None),
 'new-20261217-a23': (' · 12/18 16:10 재확인(G마켓 40,500원 쿠폰가·기존가 56,900원(28%) 유지·배송비 3,000원 롯데택배'
                      '·12/26(토) 도착 99% → 유지)', None),
 'new-20261217-a44': (' · 12/18 16:10 재확인(G마켓 34,850원 쿠폰가·기존가 41,000원(15%) 유지·무료배송 CJ택배'
                      '·오늘출발 12/21(월) 출발 예정·12/22(화) 도착 96%·품절 표기 없음 → 유지)', None),
}
n_gm = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != 'G마켓':
        continue
    suffix, newcond = gm[x['id']]
    x['sourceNote'] += suffix
    if newcond:
        x['condition'] = newcond
    x['checked'] = STAMP
    n_gm += 1
print('gm updated', n_gm)
assert n_gm == 7, n_gm

# ---- 3) lives: 시작 지난 방송 제거 (16:10 기준) ----
NOW = ('2026-12-18', '16:10')
before = len(d['lives'])
removed = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
d['lives'] = [l for l in d['lives'] if l not in removed]
print('lives removed', len(removed), [(l['date'], l['time'], l['title'][:30]) for l in removed])

# ---- 4) lives: 신규 1건 보충 (네이버 2089570 하기스, 12/21 10:00) ----
nv = json.load(open(W + '/live/nv_timeline_1605.json', encoding='utf-8'))
target = None
for k, v in nv.items():
    for it in v:
        b = it.get('broadcast') or {}
        if str(b.get('id')) == '2089570':
            target = it
assert target is not None
b = target['broadcast']
img = target['bridge']['backgroundImageUrl'] + '?type=w600_q90'
sp = target['shoppingProducts'][0]
assert sp['price'] == 261000 and sp['salePrice'] == 316800 and sp['discountRate'] == 17, sp
new_lives = [
 {
  "id": "lv-20261221-2089570",
  "date": "2026-12-21",
  "time": "10:00",
  "platform": "네이버 쇼핑라이브",
  "title": "하기스🏆굿바이2026 라이브🚩선착순 트리플 할인 +최대19%적립😍",
  "tag": "10시 선착순 7%할인쿠폰 · 기저귀 중복 할인 · 최대 19% 적립",
  "note": "하기스 · [3박스★밤부홀릭] 하기스 2027 NEW 네이처메이드 밤부 2박스 5단계(44매X4팩)여아 팬티형+1박스 3단계(64매X2팩)남아 팬티형 기저귀 316,800원 → 261,000원(17%) · 무료배송 · 하기스 스토어",
  "url": "https://shoppinglive.naver.com/livebridge/2089570",
  "image": img
 },
]
have_ids = {l['id'] for l in d['lives']}
have_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have_ids and nl['url'] not in have_urls, nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l.get('platform', '')))
print('lives', before, '->', len(d['lives']))
bad = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
assert not bad, bad

d['updatedAt'] = '2026-12-18T16:10:00+09:00'
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written; deals', len(d['deals']), 'lives', len(d['lives']))
