import json, datetime
KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
STAMP = NOW.strftime('%Y-%m-%d %H:%M')
SHORT = NOW.strftime('%m/%d %H:%M')
ISO = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
W = '/workspace/subak-hotdeal/work/20261218-1005'
P = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(P, encoding='utf-8'))
ohou = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

targets = [x for x in d['deals'] if x.get('checked') == '2026-12-18 07:12'][:25]
assert len(targets) == 25, len(targets)

for x in targets:
    sid = x['id']
    assert x['source'] == '오늘의집', (sid, x['source'])
    r = ohou[sid]
    assert int(r['price']) == x['price'], (sid, r, x['price'])
    if x.get('was') is not None:
        assert int(r['reg']) == x['was'], (sid, r, x['was'])
    assert r['sold'] == 'false' and r['buy'] == 'true', (sid, r)
    add = f"오늘의집 {x['price']:,}원"
    if x.get('was'):
        add += f"·정가 {x['was']:,}원({x['disc']}%)"
    add += " 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)"
    if r.get('rev') not in (None, ''):
        add += f"·리뷰 {r['rev']}"
    add += " → 유지"
    x['sourceNote'] = (x.get('sourceNote', '').rstrip() + ' · ' + SHORT + ' 재확인(' + add + ')').strip(' ·')
    x['checked'] = STAMP

# lives: remove broadcasts already started before 10:05
cutoff = '2026-12-18 10:05'
removed = [l for l in d['lives'] if (l['date'], l['time']) < ('2026-12-18', '10:05')]
d['lives'] = [l for l in d['lives'] if not ((l['date'], l['time']) < ('2026-12-18', '10:05'))]
print('lives removed:', [(l['id'], l['date'], l['time'], l['title'][:24]) for l in removed])

d['updatedAt'] = ISO
assert len(d['deals']) == 100
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('STAMP', STAMP, 'deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
from collections import Counter
print(Counter(x['checked'] for x in d['deals']))
