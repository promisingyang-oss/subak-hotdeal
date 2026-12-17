import json, os
from collections import Counter
P = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(P, encoding='utf-8'))
STAMP = '2026-12-18 00:08'
SHORT = '12/18 00:08'

ohou = json.load(open('/workspace/subak-hotdeal/work/20261218-0005/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open('/workspace/subak-hotdeal/work/20261218-0005/verify29_all.json', encoding='utf-8'))}

gm = {
 'new-20261217-c1': 'G마켓 9,300원·기존가 41,300원(77%) 유지·구매가능(구매하기 활성)·상품평 1,108(4.6)·무료배송 한진택배·오늘출발(오후 4시 전)·12/19(토) 도착 94%',
}

def won(n): return f'{int(n):,}원'

upd = 0
a4_changed = False
for x in d['deals']:
    if x.get('checked') != '2026-12-17 20:12':
        continue
    sid = x['id']
    if x['source'] == '오늘의집':
        r = ohou[sid]
        price = int(r['price']); reg = int(r['reg'])
        assert price == x['price'], (sid, price, x['price'])
        disc = round((reg - price) / reg * 100) if reg and reg > price else None
        note = f'오늘의집 {won(price)}'
        if reg and reg > price:
            note += f'·정가 {won(reg)}({disc}%)'
        note += ' 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)'
        if r.get('rev') not in (None, '0'):
            note += f"·리뷰 {r['rev']}"
        x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + note + ') → 유지'
    elif x['source'] == '29CM':
        r = v29[sid]
        raw = (r.get('price_raw') or '').replace(',', '').replace('원', '').strip()
        live = int(raw)
        strike = [s for s in (r.get('strike') or []) if s]
        reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x.get('was')
        optnote = '일부 사이즈 일시품절(2개 옵션)' if r.get('soldout') else '품절 표기 없음'
        if live == x['price']:
            note = f"29CM 화면 표시가 {won(live)}·정가 {won(reg)}({round((reg-live)/reg*100)}%) 유지·{optnote}"
            x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + note + ') → 유지'
        else:
            # 가격 변동 → 카드 갱신
            old = x['price']
            x['price'] = live
            x['was'] = reg
            x['disc'] = round((reg - live) / reg * 100)
            note = f"29CM 화면 표시가 {won(live)}·정가 {won(reg)}({x['disc']}%)로 인하(직전 {won(old)})·{optnote}"
            x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + note + ') → 카드 갱신'
            # condition 안의 가격 문구 교체
            c = x.get('condition', '')
            import re
            c = re.sub(r'→ [\d,]+원\(\d+%\)', f'→ {won(live)}({x["disc"]}%)', c)
            c = c.replace('리뷰 15', f"리뷰 {re.findall(r'리뷰 (\\d+)', c)[0] if re.findall(r'리뷰 (\\d+)', c) else 15}")
            x['condition'] = c
            x['note'] = f"국내생산 소프킨 원단 키즈 실내복. {x['disc']}% 클리어런스, 리뷰 15개."
            a4_changed = True
            print('PRICE DROP', sid, old, '->', live, 'disc', x['disc'], '|', c)
    else:
        note = gm[sid]
        x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + note + ') → 유지'
    x['checked'] = STAMP
    upd += 1

print('deals updated', upd, 'a4_changed', a4_changed)

d['updatedAt'] = '2026-12-18T00:12:00+09:00'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deals', len(d['deals']), Counter(x['checked'] for x in d['deals']))
print('lives', len(d['lives']), Counter(l['date'] for l in d['lives']))
