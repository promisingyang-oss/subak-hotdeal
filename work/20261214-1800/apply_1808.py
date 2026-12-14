import json, os, re, datetime
P = '/workspace/subak-hotdeal/deals.json'
D = json.load(open(P, encoding='utf-8'))
os.chdir('/workspace/subak-hotdeal/work/20261214-1800')

T = ('2026-12-14 16:05', '2026-12-14 16:06')
targets = [x for x in D['deals'] if x['checked'] in T]
assert len(targets) == 29, len(targets)

musinsa_notes = {
 'new-20261210-1': '무신사 최종 28,320원(정가 59,000원·52%) 유지·구매 가능·재고 있음 → 유지',
 'new-20261207-03': '무신사 최종 8,420원(정가 29,900원·72%) 유지·재고 있음 → 유지',
}
gm_notes = {
 'new-20261201-20': '델리 파스텔 세라믹 이유식 주방 가위 14,080원 할인가(17,600원·20%) 유지·내일 12/15(화) 출발 예정 → 유지',
 'new-20261201-19': '짱죽 실온 이유식 골고루 8팩 세트 24,510원 쿠폰가(25,800원·5%) 유지 → 유지',
 'new-20261201-01': '베베앙 고평량 로얄 플러스 물티슈 70매 20팩 16,990원 쿠폰가(20,900원·18%) 유지 → 유지',
 'gmarket-new-01': '유아식 식판 세트 16,630원 할인가(28,180원·40%) 유지·오늘출발 마감(내일 출발) → 유지',
}

counts = {'오늘의집': 0, '무신사': 0, 'G마켓': 0}
out = []
for x in D['deals']:
    if x['checked'] not in T:
        out.append(x)
        continue
    i = x['id']
    if x['source'] == '오늘의집':
        s = open(f'pages/{i}.html').read()
        m = re.search(r'"price":\{"regularPrice":(\d+),"sellingPrice":(\d+)', s)
        so = re.search(r'"isSoldOut":(true|false)', s)
        gs = re.search(r'"goodsStatus":"(\w+)"', s)
        assert m and int(m.group(2)) == x['price'] and int(m.group(1)) == x['was'], (i, m.groups() if m else None)
        assert so and so.group(1) == 'false' and gs and gs.group(1) == 'ON_SALE', i
        d = re.search(r'>(\d\d/\d\d\(.\))</span> 이내 도착 예정 <b[^>]*>(\d+)', s)
        dv = f"· {d.group(1)} 이내 도착 {d.group(2)}%" if d else ""
        note = f"· 12/14 18:04 재확인(오늘의집 판매가 {x['price']:,}원(정가 {x['was']:,}원) 유지·판매중{dv} → 유지)"
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 18:04'
        counts['오늘의집'] += 1
    elif x['source'] == '무신사':
        if i in musinsa_notes:
            note = '· 12/14 18:06 재확인(브라우저 직접 확인 · ' + musinsa_notes[i] + ')'
            x['checked'] = '2026-12-14 18:06'
        else:
            s = open(f'pages/{i}.html').read()
            assert f'"finalPrice":{x["price"]}' in s and f'"couponPrice":{x["price"]}' in s, i
            assert '"availability":"https://schema.org/InStock"' in s and '"isSoldOut":true' not in s, i
            disc = round(100 - 100 * x['price'] / x['was'])
            note = f"· 12/14 18:06 재확인(무신사 최종 {x['price']:,}원(정가 {x['was']:,}원·{disc}%) 유지·재고 있음 → 유지)"
            x['checked'] = '2026-12-14 18:06'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        counts['무신사'] += 1
    elif x['source'] == 'G마켓':
        note = '· 12/14 18:05 재확인(G마켓 ' + gm_notes[i] + ')'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 18:05'
        counts['G마켓'] += 1
    else:
        raise SystemExit('unexpected source ' + x['source'])
    out.append(x)

D['deals'] = out
assert len(D['deals']) == 100, len(D['deals'])
print('deals updated:', counts)

# ---- lives: 18시까지 시작한 12/14 방송 제거 (없으면 0) ----
removed, kept = [], []
for l in D['lives']:
    if l['date'] == '2026-12-14' and l['time'] <= '18:00':
        removed.append(l)
    else:
        kept.append(l)
print('라이브 제거:', [(l['time'], l['title'][:30]) for l in removed])

new_lives = [
 {"id": "lv-20261215-1103", "date": "2026-12-15", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "[블루밍] 12월 연말감사제 1탄_워시&보습 특집!",
  "tag": "🛁워시&보습 특집",
  "note": "러베 · [보습 3종] 러베 고보습 크림 150ml 2개 + 세라마이드 로션 200ml 1개 35,400원 · 무료배송",
  "url": "https://shoppinglive.naver.com/livebridge/2087005",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMDlfNzk/MDAxNzk2ODA2NzIzODg0.7JqkdVd91uhutZRNGi2eTRyJCA8K9pUpCTPzzvUp5-0g.1EhOdeE4keg0RPcg8bnPZERVIVwYzypKnnJIjwCn3KEg.JPEG/image.jpg?type=w600_q90"},
]
ids = {l['id'] for l in kept}
urls = {l['url'] for l in kept}
for nl in new_lives:
    assert nl['id'] not in ids, nl['id']
    assert nl['url'] not in urls, nl['url']
for nl in new_lives:
    idx = max([k for k, l in enumerate(kept) if l['date'] == nl['date']] or [len(kept) - 1])
    kept.insert(idx + 1, nl)
D['lives'] = kept
print('lives:', len(removed), '제거 →', len(D['lives']), '건')
from collections import Counter
print(sorted(Counter(l['date'] for l in D['lives']).items()))

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).replace(microsecond=0)
D['updatedAt'] = now.isoformat()
json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updatedAt', D['updatedAt'])
print('deals', len(D['deals']), 'lives', len(D['lives']), 'weekend', len(D['weekend']), 'gonggu', len(D['gonggu']))
