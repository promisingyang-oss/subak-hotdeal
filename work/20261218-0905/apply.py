import json, datetime
KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
STAMP = NOW.strftime('%Y-%m-%d %H:%M')
SHORT = NOW.strftime('%m/%d %H:%M')
ISO = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
W = '/workspace/subak-hotdeal/work/20261218-0905'
P = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(P, encoding='utf-8'))

ohou = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
deliv = json.load(open(W + '/ohou_delivery.json', encoding='utf-8'))

COND = {
 'new-20261217-c1': '41,300 → 9,300원(77%) · 무료배송(한진택배) · 오늘출발(오후 4시 전) · 12/19(토) 도착 94% · 제주/도서 3,000원',
 'new-20261217-c4': '44,000 → 22,500원(48%) · 무료배송 · 제주/도서 3,000원 추가 · 12:00까지 결제 시 오늘 출발 · 12/23(수) 이내 도착 99% · 리뷰 45 · 구매 TOP 50 구강용품',
 'new-20261217-c5': '27,900 → 9,900원(64%) · 무료배송 · 제주/도서 배송 불가 · 리뷰 5,796 · 12/28(월) 이내 도착 94%',
 'new-20261217-c6': '25,700 → 17,900원(30%) · 무료배송 · 제주/도서 5,000원 추가 · 12/21(월) 이내 도착',
 'new-20261217-b2': '무료배송 · 15:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 · 4가지 맛 8봉 세트',
 'new-20261217-b3': '무료배송 · 25~36개월 어린이치즈 60매 · 12/22(화) 이내 도착 93% · 후기 596',
 'new-20261217-b4': '무료배송 · 12:00까지 결제 시 오늘 출발 · 12/22(화) 이내 도착 91% · 치즈·버터 순위 5위 · 후기 41',
 'new-20261217-b5': '무료배송 · 12:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 · 개별포장 6개입 ×3박스 구성',
 'new-20261217-b6': '3,000원 배송비(1만원 이상 무료) · 14:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 · 단호박 6개입',
 'new-20261217-2': '배송 3,000원 선결제(제주/도서 5,000원) · 자기주도 이유식 흡착식판 · 12/23(수) 이내 도착 예정 · 리뷰 1(5.0)',
 'new-20261216-3': '48% 할인 · 무료배송 · 캡형 100매 10팩(1,000매) · 1매당 12원 · 리뷰 146(4.9) · 13:00까지 결제 시 오늘 출발 · 12/22(화) 이내 92%',
 'new-20261216-4': '36% 할인 · 무료배송 · 360g×3개입(1캔당 9,080원) · 리뷰 22(5.0) · 임페리얼XO 기준(아이엠마더·산양 옵션은 가격 상이) · 12:00까지 결제 시 오늘 출발 · 12/23(수) 이내 98%',
}

targets = [x for x in d['deals'] if x.get('checked') == '2026-12-18 00:08']
assert len(targets) == 25, len(targets)

for x in targets:
    sid = x['id']
    if x['id'] in COND:
        x['condition'] = COND[x['id']]
    if x['source'] == '오늘의집':
        r = ohou[sid]
        assert int(r['price']) == x['price'] and int(r['reg']) == x['was'], (sid, r, x['price'], x['was'])
        assert r['sold'] == 'false' and r['buy'] == 'true', (sid, r)
        add = f"오늘의집 {x['price']:,}원·정가 {x['was']:,}원({x['disc']}%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)"
        if r.get('rev') not in (None, ''):
            add += f"·리뷰 {r['rev']}"
        add += " → 유지"
    elif x['source'] == '29CM':
        r = v29[sid]
        raw = (r.get('price_raw') or '').replace(',', '').replace('원', '').strip()
        live = int(raw)
        strike = [s for s in (r.get('strike') or []) if s]
        reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x.get('was')
        assert live == x['price'] and reg == x['was'], (sid, live, reg, x['price'], x['was'])
        if sid == 'new-20261217-a5':
            opt = '일부 사이즈 일시품절(2개 옵션), 상품 판매중'
        else:
            opt = '품절 표기 없음'
        add = f"29CM 화면 표시가 {live:,}원·정가 {reg:,}원({x['disc']}%) 유지·{opt} → 유지"
    elif x['source'] == 'G마켓':
        add = "G마켓 9,300원·기존가 41,300원(77%) 유지·무료배송 한진택배·오늘출발(오후 4시 전)·12/19(토) 도착 94%·품절 표기 없음 → 유지"
    else:
        raise Exception('unexpected source ' + x['source'])
    x['sourceNote'] = (x.get('sourceNote', '').rstrip() + ' · ' + SHORT + ' 재확인(' + add + ')').strip(' ·')
    x['checked'] = STAMP

# lives: remove broadcasts already started before 09:05
removed = [l for l in d['lives'] if (l['date'], l['time']) < ('2026-12-18', '09:05')]
d['lives'] = [l for l in d['lives'] if not ((l['date'], l['time']) < ('2026-12-18', '09:05'))]
print('lives removed:', [(l['id'], l['date'], l['time'], l['title'][:20]) for l in removed])

d['updatedAt'] = ISO
assert len(d['deals']) == 100
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('STAMP', STAMP, 'deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
from collections import Counter
print(Counter(x['checked'] for x in d['deals']))
