import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261220-2000'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2000_1220.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = json.load(open(W + '/verify29_summary.json', encoding='utf-8'))
vergm = json.load(open(W + '/verify_gm.json', encoding='utf-8'))
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 24, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 12, '29CM': 7, 'G마켓': 5}

# ---- 72시간 규칙 ----
old = [(x['id'], x['addedAt']) for x in d['deals'] if datetime.datetime.fromisoformat(x['addedAt']) < now - datetime.timedelta(hours=72)]
print('older than 72h:', old)
assert old == [], old
oldest = min(x['addedAt'] for x in d['deals'])
print('oldest addedAt', oldest, 'elapsed_h', round((now - datetime.datetime.fromisoformat(oldest)).total_seconds() / 3600, 2))

def num(s):
    return int(re.sub(r'[^0-9]', '', s))

kept = 0
for x in sel:
    i = x['id']
    assert x['checked'] == '2026-12-20 16:04', (i, x['checked'])
    if x['source'] == '오늘의집':
        v = ver[i]
        assert str(v['status']) == '200', (i, v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
        assert v['sold_word'] is False, (i, v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        note = (' · 12/20 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    elif x['source'] == '29CM':
        v = ver29[i]
        assert v['imp'] == 'chrome110', (i, v)
        live = num(v['price']); reg = num(v['strike'][0])
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        if i == 'new-20261220-a5':
            assert v['soldout'] is True
            note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·일부 옵션 1개만 일시품절(사이즈 190 SOLD_OUT·나머지 5개 ON_STOCK)·상품 판매중) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
        elif i == 'new-20261220-a7':
            assert v['soldout'] is True
            note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·일부 옵션 1개만 일시품절(사이즈 130 SOLD_OUT·나머지 4개 ON_STOCK)·상품 판매중) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
        else:
            assert v['soldout'] is False
            note = (' · 12/20 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·품절 표기 없음) → 유지'
                    % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    elif x['source'] == 'G마켓':
        v = vergm[i]
        assert v['goodscode'] in x['url'], (i, v)
        live = v['price']; reg = v['was']
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert v['disc'] == x['disc'], (i, v['disc'], x['disc'])
        note = (' · 12/20 %s 재확인(web_fetch: G마켓 %s원 쿠폰가·기존가 %s원(%s%%) 유지·%s) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['note']))
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 24, kept
print('kept', kept)

# ---- 라이브: 지난 방송 제거 (20:00 시작 네이버 2건) ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 2, removed
assert {r[0] for r in removed} == {'lv-20261220-2000-1', 'lv-20261220-2120713'}, removed
assert len(d['lives']) == 148, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past

for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

d['updatedAt'] = NOWISO

# final checks
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))
print('lives today:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in d['lives'] if l['date'] == '2026-12-20'])

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
