import json

W = '/workspace/subak-hotdeal/work/20261218-1305'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
OLD = '2026-12-18 09:08'
STAMP = '2026-12-18 13:10'
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}

# ---- 1) deals: 오늘의집 11건 재확인 ----
n_up = 0
for x in list(d['deals']):
    if x.get('checked') != OLD:
        continue
    if x['source'] == '오늘의집':
        v = ver[x['id']]
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'] and reg == x.get('was'), (x['id'], live, reg)
        assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
        disc = round((reg - live) / reg * 100) if reg else x['disc']
        x['sourceNote'] += (' · 12/18 13:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·품절 아님·구매 가능'
                            '·후기 %s) → 유지'
                            % (format(live, ','), format(reg, ','), disc, v['rev']))
        x['checked'] = STAMP
        n_up += 1
print('ohou updated', n_up)

# ---- 2) deals: 29CM 13건 재확인 (a5는 가격 인하 반영) ----
n29 = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '29CM':
        continue
    r = v29[x['id']]
    pn = int(r['price_raw'].replace(',', '').replace('원', '').strip())
    sn = int(r['strike'][0].replace(',', '').replace('원', ''))
    assert sn == x['was'], (x['id'], sn, x['was'])
    if x['id'] == 'new-20261217-a5':
        # 가격 인하: 20,190 -> 17,900 (49% -> 55%), 일부 사이즈(90·150) 일시품절, 100~140 판매중
        old_price = x['price']
        assert pn == 17900 and old_price == 20190 and r['soldout'] is True
        disc = round((sn - pn) / sn * 100)
        assert disc == 55, disc
        x['price'] = pn
        x['disc'] = disc
        x['condition'] = x['condition'].replace('20,190원(49%)', '%s원(%d%%)' % (format(pn, ','), disc))
        assert '17,900원(55%)' in x['condition'], x['condition']
        x['sourceNote'] += (' · 12/18 13:10 재확인(29CM 화면 표시 20,190원→17,900원으로 인하(49%→55%)·정가 39,900원 유지'
                            '·일부 사이즈 일시품절(90·150), 100~140 판매중·상품 판매중·리뷰 21) → 가격 인하 반영 유지')
        x['checked'] = STAMP
        n29 += 1
        continue
    assert pn == x['price'], (x['id'], pn, x['price'])
    assert r['soldout'] is False, (x['id'], r.get('soldout_ctx'))
    x['sourceNote'] += (' · 12/18 13:10 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·품절 표기 없음 → 유지)'
                        % (format(pn, ','), format(sn, ','), x['disc']))
    x['checked'] = STAMP
    n29 += 1
print('29cm updated', n29)

# ---- 3) deals: G마켓 1건 (이미지 페이지 web_fetch·브라우저 확인) ----
g = [x for x in d['deals'] if x.get('checked') == OLD and x['source'] == 'G마켓']
assert len(g) == 1 and g[0]['id'] == 'new-20261217-c1', [x['id'] for x in g]
x = g[0]
x['sourceNote'] += (' · 12/18 13:10 재확인(G마켓 9,300원·기존가 41,300원(77%) 유지·무료배송(한진택배)'
                    '·오늘출발(오후 4시 전)·12/19(토) 도착 94%·상품평 1,108(4.6)·구매하기 활성) → 유지')
x['checked'] = STAMP
print('gm updated 1')

# ---- 4) lives: 시작 지난 방송 제거 (13:10 기준) ----
NOW = ('2026-12-18', '13:10')
before = len(d['lives'])
removed = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
d['lives'] = [l for l in d['lives'] if l not in removed]
print('lives removed', len(removed), [(l['date'], l['time'], l['title'][:30]) for l in removed])

# ---- 5) lives: 네이버 신규 보충 2건 (식료품: 꼬미양 양고기·우고래빗 견과류) ----
new_lives = [
 {
  "id": "lv-20261222-2109574",
  "date": "2026-12-22",
  "time": "10:00",
  "platform": "네이버 쇼핑라이브",
  "title": "[우고래빗]🎄12월 홀리데이+세일 특가 LIVE ~61%🎄",
  "tag": "",
  "note": "우고래빗 · 우고래빗 하루견과 올웨이즈 선물세트 매일 한줌 견과류 60봉 69,900원 → 48,900원(30%) · 우고래빗",
  "url": "https://shoppinglive.naver.com/livebridge/2109574",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfMzMg/MDAxNzk3NDkxOTY5Nzcz.6T-vqKUZVT8u1NMp6fO2Ht8x4kMuCXRvvdLIX4nkUMYg._twRMOkpEk0tuBW_NHKL07C6utcLaVeQMQtJMDe6stAg.PNG/image.png?type=w600_q90"
 },
 {
  "id": "lv-20261222-2090214",
  "date": "2026-12-22",
  "time": "18:00",
  "platform": "네이버 쇼핑라이브",
  "title": "🎄 산타 몰래 준비한 꼬미양 특별 LIVE!",
  "tag": "",
  "note": "꼬미양 · [꼬미양] 신라호텔 납품 숄더랙 500g+500g 뉴질랜드 캠핑 양고기 양갈비 목초육 숄더렉 1kg 107,000원 → 55,000원(48%) · 꼬미양",
  "url": "https://shoppinglive.naver.com/livebridge/2090214",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfMjI0/MDAxNzk3NDczMzUxNzM2.fXycQ3sV-Xz-77DXBs-HauCzctSqci-9Kz4r21y8RKog.GQacpahLdRI2DDF4f5375puCoNY-swGsx3a1oYzdjVwg.PNG/image.png?type=w600_q90"
 },
]
have_ids = {l['id'] for l in d['lives']}
have_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have_ids and nl['url'] not in have_urls
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l.get('platform', '')))
print('lives', before, '->', len(d['lives']))

d['updatedAt'] = '2026-12-18T13:10:00+09:00'
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written; deals', len(d['deals']), 'lives', len(d['lives']))
