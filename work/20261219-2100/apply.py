import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261219-2100'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2100_1219.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
OLD = '2026-12-19 17:06'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-19' and now.hour == 21, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 24, len(sel)

GM = {
 'new-20261218-2': ('web_fetch: G마켓 24,570원 쿠폰가·기존가 40,900원(39%) 유지·파파스토이몰·무료배송 롯데택배'
                    '·제주 3,000/도서산간 5,000원·오늘출발 주말·공휴일로 12/21(월) 출발 예정·12/23(수)까지 도착 확률 87%'
                    '·상품평 0개 표기(하단 상품평 1·구매 5)·품절 표기 없음 → 유지)'),
 'new-20261218-3': ('web_fetch: G마켓 14,750원 쿠폰가·기존가 16,390원(10%) 유지·공식 방그레 방그레물티슈'
                    '·무료배송 롯데택배·제주 5,000/도서산간 5,000원·오늘출발 주말·공휴일로 12/21(월) 출발 예정'
                    '·12/22(화) 도착 90%·12/23(수) 99%·12/24(목) 99%·상품평 0개 표기·품절 표기 없음 → 유지)'),
 'new-20261217-a19': ('web_fetch: G마켓 6,720원 쿠폰가·기존가 25,700원(73%) 유지·캐릭토피아 (15%쿠폰) 표기'
                      '·무료배송 한진택배·제주 3,000/도서산간 5,000원·오늘출발 주말·공휴일로 12/21(월) 출발 예정'
                      '·12/22(화) 도착 90%·3개 이상 사면 개당 100원 할인·상품평 0개 표기·품절 표기 없음 → 유지)'),
 'new-20261217-a21': ('web_fetch: G마켓 9,900원 할인가·기존가 13,000원(23%) 유지·봉봉e몰·1+1(1개 사면 1개 더)'
                      '·2개 이상 사면 개당 500원 할인·배송비 2,700원 롯데택배·제주 5,000/도서산간 8,000원'
                      '·12/22(화) 출발 예정·12/23(수) 도착 52%·상품평 0개 표기·품절 표기 없음 → 유지)'),
 'new-20261217-a22': ('web_fetch: G마켓 19,410원 쿠폰가·기존가 29,850원(34%) 유지·공식 바이시유 스타배송'
                      '·상품평 0개 표기(하단 상품평 3·구매 3)·품절 표기 없음 → 유지)'),
 'new-20261217-a23': ('web_fetch: G마켓 40,500원 쿠폰가·기존가 56,900원(28%) 유지·나이키 GTG mall'
                      '·배송비 3,000원 롯데택배·제주 3,000/도서산간 6,000원·주말·공휴일로 12/28(월) 출발 예정'
                      '·12/29(화) 도착 확률 99%·상품평 0개 표기·품절 표기 없음 → 유지)'),
 'new-20261217-a44': ('web_fetch: G마켓 34,850원 쿠폰가·기존가 41,000원(15%) 유지·티파타파·무료배송 CJ택배'
                      '·오늘출발 주말·공휴일로 12/21(월) 출발 예정·12/22(화) 도착 96%·12/23(수) 99%'
                      '·상품평 0개 표기·품절 표기 없음 → 유지)'),
}

n = 0
for x in sel:
    if x['source'] == '오늘의집':
        assert x['checked'] == OLD, x['id']
        v = ver[x['id']]
        assert str(v['status']) == '200', (x['id'], v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (x['id'], live, x['price'])
        if x['was'] is not None:
            assert reg == x['was'], (x['id'], reg, x['was'])
            disc = x['disc']
            assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg - live) / reg * 100)
        else:
            assert reg == live, (x['id'], reg, live)
        disc_txt = ('%d%%' % x['disc']) if x['disc'] is not None else '-'
        note = (' · 12/19 %s 재확인(오늘의집 %s원·정가 %s원(%s) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                % (STAMP[11:], format(live, ','), format(reg, ',') if reg else '-',
                   disc_txt, v['rev']))
        x['sourceNote'] += note
        x['checked'] = STAMP
        n += 1
    else:
        assert x['source'] == 'G마켓' and x['id'] in GM, x['id']
        assert x['checked'] == OLD, x['id']
        x['sourceNote'] += ' · 12/19 %s 재확인(%s' % (STAMP[11:], GM[x['id']])
        x['checked'] = STAMP
        n += 1
print('kept', n)
assert n == 24, n

# ---- 2) 라이브: 지난 방송(<= now) 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 4, removed
assert len(d['lives']) == 157, len(d['lives'])

# ---- 3) 보존 필드 확인 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

# ---- 4) 72시간 경과 확인 ----
expired = []
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    age = (now - a).total_seconds() / 3600
    if age >= 72:
        expired.append((x['id'], x['addedAt'], round(age, 2)))
print('expired >=72h:', expired)
oldest = sorted((datetime.datetime.fromisoformat(x['addedAt']), x['id']) for x in d['deals'])[:4]
print('oldest addedAt:', [(i, a.strftime('%Y-%m-%d %H:%M'), round((now-a).total_seconds()/3600,2)) for a, i in oldest])
assert not expired, expired

# ---- 5) updatedAt ----
d['updatedAt'] = NOWISO

# ---- 6) 검증 ----
deals = d['deals']
assert len(deals) == 100, len(deals)
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert all(x['image'] for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
print('checked dist:', dict(sorted(Counter(x['checked'] for x in deals).items())))
print('cats:', dict(Counter(x['cat'] for x in deals)))
print('sources:', dict(Counter(x['source'] for x in deals)))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

print('written', NOWISO, STAMP)
