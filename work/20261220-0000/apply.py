import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261220-0000'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0000_1220.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
OLD = '2026-12-19 20:05'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-20' and now.hour == 0, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)

# ---- 1) 순환 점검 25건 (오늘의집 24 + G마켓 1) ----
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
            assert reg == live, (x['id'], reg)
        note = (' · 12/20 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                % (STAMP[11:], format(live, ','), format(reg, ',') if reg else '-',
                   x['disc'] if x['disc'] is not None else '-', v['rev']))
    elif x['source'] == 'G마켓':
        assert x['id'] == 'new-20261217-b29' and x['checked'] == OLD, x['id']
        note = (' · 12/20 %s 재확인(web_fetch: G마켓 20,400원 쿠폰가·기존가 27,900원(26%%) 유지'
                '·무료배송(CJ택배)·12/23(수) 출발 예정·12/24(목)까지 도착 99%%·상품평 0'
                '·2개 이상 구매 시 개당 500원 할인·품절 표기 없음 → 유지)' % STAMP[11:])
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    n += 1
print('kept', n)
assert n == 25, n

# ---- 2) 라이브: 지난 방송(<= now) 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 0, removed
assert len(d['lives']) == 157, len(d['lives'])

# ---- 3) 라이브: 12/27 신규 4건 (카카오 캘린더 12/27 식품 탭 신규 오픈) ----
suffix = ' (12/20 %s 카카오 캘린더 12/27 식품 탭 신규 오픈 확인)' % STAMP[11:]
new_lives = [
    {
        "id": "lv-20261227-62887",
        "date": "2026-12-27",
        "time": "19:00",
        "platform": "카카오 쇼핑라이브",
        "title": "소곱창 4900원 밀떡증정 올해 마지막특가 사은품증정",
        "tag": "소곱창 4900원 무료배송",
        "note": "집에서 먹자 · 곱이고운 소곱창/대창/막창/모둠곱창+참소스증정 20,100원 · 무료배송" + suffix,
        "url": "https://shoppinglive.kakao.com/live/62887",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261210121014_18b6e74ab1bb4bb39f689288c7ca2234.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261227-63081",
        "date": "2026-12-27",
        "time": "19:00",
        "platform": "카카오 쇼핑라이브",
        "title": "파미고 유기농 프리미엄 오일 선착순 올레샷 추가 증정!",
        "tag": "구매왕 현대백화점 케이크",
        "note": "현대푸드마켓 · 파미고 스페인 유기농 엑스트라버진 올리브유 500ml 2입+미니어처 선물세트/레몬&발사믹 올리브유/미오솔 올리브유 포함 39,600원 · 무료배송" + suffix,
        "url": "https://shoppinglive.kakao.com/live/63081",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261217210100_15b400fa8645471fb8a9ff77b3d0d31b.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261227-63087",
        "date": "2026-12-27",
        "time": "19:00",
        "platform": "카카오 쇼핑라이브",
        "title": "제뚝딱김 매운 맛에 진심! 스트레스 순삭 먹조합",
        "tag": "라이브 특가 혜택",
        "note": "죽지않는샵 · ㅈㄸㄸ김 불닭김 3set (30봉) 75,000원 · 배송비 3,000원" + suffix,
        "url": "https://shoppinglive.kakao.com/live/63087",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261216154130_f6cc4c3f8b9b48478c96bde67b0c8146.png?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261227-62733",
        "date": "2026-12-27",
        "time": "20:30",
        "platform": "카카오 쇼핑라이브",
        "title": "우유 케이크와 함께하는 2026년의 마지막 파티!",
        "tag": "주문인증",
        "note": "미스터밀크 · 제주 성이시돌 목장 시그니처 우유 케이크(유기농 우유 크림) 39,900원 · 무료배송" + suffix,
        "url": "https://shoppinglive.kakao.com/live/62733",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261204163150_1c20f6c6d1f246d58a6b794b669aedd7.jpg?type=thumb&opt=R1080x1080",
    },
]
have_ids = {l['id'] for l in d['lives']}
have_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have_ids, nl['id']
    assert nl['url'] not in have_urls, nl['url']
    d['lives'].append(nl)
print('lives added', len(new_lives))

# ---- 4) 보존 필드 확인 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

# ---- 5) 72시간 경과 확인 ----
expired = []
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    age = (now - a).total_seconds() / 3600
    if age >= 72:
        expired.append((x['id'], x['addedAt'], round(age, 2)))
print('expired >=72h:', expired)
assert expired == [], expired
oldest = sorted((datetime.datetime.fromisoformat(x['addedAt']), x['id']) for x in d['deals'])[:3]
print('oldest addedAt:', [(i, a.strftime('%Y-%m-%d %H:%M'), round((now-a).total_seconds()/3600,2)) for a, i in oldest])

# ---- 6) updatedAt ----
d['updatedAt'] = NOWISO

# ---- 7) 검증 ----
deals = d['deals']
assert len(deals) == 100, len(deals)
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert all(x['image'] for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
for x in deals:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    assert (now - a).total_seconds() / 3600 < 72, (x['id'], x['addedAt'])
print('checked dist:', dict(sorted(Counter(x['checked'] for x in deals).items())))
print('cats:', dict(Counter(x['cat'] for x in deals)))
print('sources:', dict(Counter(x['source'] for x in deals)))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
print('past lives remaining:', len(past))
assert not past

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

print('written', NOWISO, STAMP)
