import json

W = '/workspace/subak-hotdeal/work/20261218-1405'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
OLD = '2026-12-18 10:07'
STAMP = '2026-12-18 14:10'
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

# ---- 1) deals: 오늘의집 25건 재확인 ----
n_up = 0
for x in list(d['deals']):
    if x.get('checked') != OLD:
        continue
    assert x['source'] == '오늘의집', x['id']
    v = ver[x['id']]
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live)
    assert (reg == x['was']) if x.get('was') else (reg == live), (x['id'], reg, x.get('was'))
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    if x.get('was'):
        disc = x['disc']
        assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc)
        x['sourceNote'] += (' · 12/18 14:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                            % (format(live, ','), format(reg, ','), disc, v['rev']))
    else:
        x['sourceNote'] += (' · 12/18 14:10 재확인(오늘의집 %s원 유지·재고 있음(isSoldOut false)'
                            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                            % (format(live, ','), v['rev']))
    x['checked'] = STAMP
    n_up += 1
print('ohou updated', n_up)
assert n_up == 25, n_up

# ---- 2) lives: 시작 지난 방송 제거 (14:10 기준) ----
NOW = ('2026-12-18', '14:10')
before = len(d['lives'])
removed = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
d['lives'] = [l for l in d['lives'] if l not in removed]
print('lives removed', len(removed), [(l['date'], l['time'], l['title'][:30]) for l in removed])

# ---- 3) lives: 네이버 신규 보충 1건 (유팡맘마 양띠에디션, dc:6 키즈) ----
new_lives = [
 {
  "id": "lv-20261222-2130782",
  "date": "2026-12-22",
  "time": "11:00",
  "platform": "네이버 쇼핑라이브",
  "title": "🐑유팡맘마 양띠에디션 출시! 라이브 1시간 최대 행사🍼",
  "tag": "양띠에디션 10% 중복할인 · 오늘출발 무료배송",
  "note": "유팡 · [2027 NEW] 유팡맘마 양띠에디션 세트 PPSU 젖병 150ml 신생아 아기 80,000원 → 33,000원(58%) · 무료배송 · 유팡UPANG",
  "url": "https://shoppinglive.naver.com/livebridge/2130782",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTRfMTE4/MDAxNzk3MjIzOTQ2OTI3.C5KHaW6DfmH6QVmpAkAgYN1FkeMGHjVVRb4tLwNJjOgg.ugmL-mA84QmEHP6tYnpi8S1aRNKVKTSftIarqHbQfn0g.JPEG/image.jpg?type=w600_q90"
 },
]
have_ids = {l['id'] for l in d['lives']}
have_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have_ids and nl['url'] not in have_urls
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l.get('platform', '')))
print('lives', before, '->', len(d['lives']))

d['updatedAt'] = '2026-12-18T14:10:00+09:00'
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written; deals', len(d['deals']), 'lives', len(d['lives']))
