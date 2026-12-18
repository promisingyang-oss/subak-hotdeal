import json

W = '/workspace/subak-hotdeal/work/20261218-1505'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
OLD = '2026-12-18 11:10'
STAMP = '2026-12-18 15:10'
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

# ---- 1) deals: 오늘의집 24건 재확인 ----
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
        x['sourceNote'] += (' · 12/18 15:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                            % (format(live, ','), format(reg, ','), disc, v['rev']))
    else:
        x['sourceNote'] += (' · 12/18 15:10 재확인(오늘의집 %s원 유지·재고 있음(isSoldOut false)'
                            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                            % (format(live, ','), v['rev']))
    x['checked'] = STAMP
    n_up += 1
print('ohou updated', n_up)
assert n_up == 24, n_up

# ---- 2) deals: G마켓 1건 (web_fetch 확인) ----
g = [x for x in d['deals'] if x.get('checked') == OLD and x['source'] == 'G마켓']
assert len(g) == 1 and g[0]['id'] == 'new-20261217-b29', [x['id'] for x in g]
x = g[0]
assert x['price'] == 20400 and x['was'] == 27900 and x['disc'] == 26
x['sourceNote'] += (' · 12/18 15:10 재확인(G마켓 20,400원 쿠폰가·기존가 27,900원(26%) 유지·무료배송(CJ택배)'
                    '·12/22(화) 출발 예정·12/23(수) 도착 99%·상품평 2·품절 표기 없음 → 유지)')
x['checked'] = STAMP
print('gm updated 1')

# ---- 3) lives: 시작 지난 방송 제거 (15:10 기준) ----
NOW = ('2026-12-18', '15:10')
before = len(d['lives'])
removed = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
d['lives'] = [l for l in d['lives'] if l not in removed]
print('lives removed', len(removed), [(l['date'], l['time'], l['title'][:30]) for l in removed])

# ---- 4) lives: 신규 1건 보충 (카카오 63168) ----
# (네이버 2123596·2097609는 기존 lv-20261221-13·lv-20261222-1102로 이미 등록됨)
new_lives = [
 {
  "id": "lv-20261220-63168",
  "date": "2026-12-20",
  "time": "17:30",
  "platform": "카카오 쇼핑라이브",
  "title": "[제주직송] 26년 첫수확 구좌당근 3kg 5kg",
  "tag": "톡채널 친구시 추가할인",
  "note": "맛집삼촌 · [26년 첫 수확] 아삭달근한 흙당근 제주 구좌당근 중 3kg외 49,800원 · 무료배송",
  "url": "https://shoppinglive.kakao.com/live/63168",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261218145545_547caf71a6b444cd8716298dfd660c58.png?type=thumb&opt=R1080x1080"
 },
]
have_ids = {l['id'] for l in d['lives']}
have_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have_ids and nl['url'] not in have_urls, nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l.get('platform', '')))
print('lives', before, '->', len(d['lives']))
# verify no started lives remain
bad = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
assert not bad, bad

d['updatedAt'] = '2026-12-18T15:10:00+09:00'
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written; deals', len(d['deals']), 'lives', len(d['lives']))
