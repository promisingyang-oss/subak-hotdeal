# -*- coding: utf-8 -*-
import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1800'
PATH = '/workspace/subak-hotdeal/deals.json'
KST = datetime.timezone(datetime.timedelta(hours=9))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1800_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
cands = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 18, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 25 and len(set(targets)) == 25
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 25, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 22, '29CM': 2, 'G마켓': 1}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 14:08' for x in sel)

# ---- 72시간 규칙: 이번 회차 도래 0건 (다음 도래 18:10 2건) ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [x['id'] for x in expired])
assert expired == [], [x['id'] for x in expired]
oldest = min(d['deals'], key=lambda x: x['addedAt'])
print('oldest addedAt', oldest['id'], oldest['addedAt'], round((now - datetime.datetime.fromisoformat(oldest['addedAt'])).total_seconds() / 3600, 2), 'h')
for o in sorted(d['deals'], key=lambda x: x['addedAt'])[:4]:
    print('  next', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---- 오늘의집: 21건 유지 + 1건(a14 일시품절) 교체 ----
kept = 0
soldout_ids = []
for x in sel:
    if x['source'] != '오늘의집':
        continue
    i = x['id']
    v = ver[i]
    assert str(v['status']) == '200', (i, v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (i, live, x['price'])
    assert reg == x['was'], (i, reg, x['was'])
    calc = (reg - live) / reg * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], calc)
    if v['sold'] == 'true' or v['sold_word'] is True:
        # 일시품절: 유지하지 않고 교체 대상
        assert i == 'new-20261220-a14', (i, v)
        assert v['sold'] == 'true' and v['sold_word'] is True, (i, v)
        soldout_ids.append(i)
        print('SOLD OUT -> replace', i, x['name'], x['price'])
        continue
    assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
    assert v['sold_word'] is False, (i, v)
    x['sourceNote'] += (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                        % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['checked'] = STAMP
    kept += 1
assert kept == 21, kept
assert soldout_ids == ['new-20261220-a14'], soldout_ids
print('ohou kept', kept, 'soldout replaced', soldout_ids)

# ---- 29CM 2건: 유지 ----
def won(s):
    return int(s.replace(',', '').replace('원', '').strip())

c29 = 0
for x in sel:
    if x['source'] != '29CM':
        continue
    i = x['id']
    r = ver29[i]
    assert r.get('imp') and r.get('price_raw'), (i, r)
    pr = won(r['price_raw'])
    strike = [won(s) for s in r.get('strike') or []]
    assert strike and strike[0] == x['was'], (i, strike, x['was'])
    assert pr == x['price'], (i, pr, x['price'])
    assert r['soldout'] is False and r.get('soldout_opt', 0) == 0, (i, r)
    x['sourceNote'] += (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·옵션 ON_STOCK·품절 표기 없음) → 유지'
                        % (STAMP[11:], format(pr, ','), format(x['was'], ','), x['disc']))
    x['checked'] = STAMP
    c29 += 1
assert c29 == 2, c29
print('29cm kept', c29)

# ---- G마켓 1건: 유지 (web_fetch 확인) ----
gm = [x for x in sel if x['source'] == 'G마켓']
assert len(gm) == 1 and gm[0]['id'] == 'new-20261221-2', [x['id'] for x in gm]
x = gm[0]
x['sourceNote'] += (' · 12/21 %s 재확인(G마켓 상품 페이지 web_fetch · 할인률 76%%·기존가 39,600원·쿠폰가 9,290원 유지'
                    '·무료배송(한진택배, 제주 3,000/도서산간 5,000)·12/22(화) 출발 예정·12/23(수) 도착 확률 88%%·품절 표기 없음) → 유지'
                    % STAMP[11:])
x['checked'] = STAMP
print('gmarket kept', x['id'])

# ---- 교체: new-20261220-a14(일시품절) → new-20261221-11 코코베어 뽀글이 유아 귀달이 캡모자 ----
c = cands['1963605']
assert c['price'] == 12800 and c['was'] == 25600 and c['disc'] == 50, c
assert c['isSoldOut'] is False and c['isBuyable'] is True and c['soldout_word'] is False, c
assert c['img_status'] == 200 and c['img_size'] == [1000, 1000], c
new_deal = {
    "id": "new-20261221-11",
    "name": "코코베어 뽀글이 유아 귀달이 캡모자 205046",
    "brand": "엠케이베이비",
    "price": 12800,
    "was": 25600,
    "disc": 50,
    "unitLabel": "",
    "unitValue": None,
    "unitBase": None,
    "unitWord": "",
    "badges": ["조건부 무료배송"],
    "condition": "25,600 → 12,800원(50%) · 배송비 3,000원(50,000원 이상 무료배송) · 제주/도서 3,000~5,000원 추가 · 44~50cm(70g 이내)·아이보리/코코아/브라운 3컬러 · 12/23(수) 이내 도착 예정 · 리뷰 1(5.0)",
    "source": "오늘의집",
    "sourceNote": ("2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 25,600원 → 12,800원(50%%) · 코코베어 뽀글이 유아 귀달이 캡모자 205046"
                   "(44~50cm·70g 이내·면 100%%·아이보리/코코아/브라운 3컬러) · 배송비 3,000원(50,000원 이상 무료배송·제주/도서 3,000~5,000원 추가)"
                   " · 12/23(수) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 1·스크랩 78"
                   " · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: 일시품절(isSoldOut true·goodsStatus OUT_OF_STOCK·상품 페이지 '일시품절' 표기)된 모던하우스 마이 윈터 패딩 모자 로맨스핑크(new-20261220-a14)를 내려 같은 키즈 카테고리 새 특가로 대체 등록") % STAMP,
    "checked": STAMP,
    "url": "https://store.ohou.se/goods/1963605",
    "refUrl": "",
    "note": "엠케이베이비 코코베어 뽀글이 유아 귀달이 캡모자(아이보리/코코아/브라운·44~50cm). 50% 할인 12,800원, 리뷰 1(5.0).",
    "ages": ["infant", "toddler"],
    "cat": "키즈",
    "emoji": "🧣",
    "image": c['og_image'],
    "addedAt": NOWISO,
}
idx = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261220-a14')
old_a14 = d['deals'][idx]
d['deals'][idx] = new_deal
print('replaced', old_a14['id'], '->', new_deal['id'], 'at index', idx)

# ---- 라이브: 지난 방송 제거 & 신규 보충 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed))
for r in sorted(removed, key=lambda r: (r[1], r[2], r[0])):
    print('  ', r)
assert len(removed) == 1 and removed[0][0] == 'lv-20261221-1800', removed

new_live = {
    "id": "lv-20261222-63232",
    "date": "2026-12-22",
    "time": "14:30",
    "platform": "카카오 쇼핑라이브",
    "title": "[30구 + 30구] 닥터안스에그 무항생제 특가전",
    "tag": "구매인증 한판 더 EVENT",
    "note": "닥터안스에그 · 무항생제 인증 수의사 계란 햇달걀/대란/특란 (30구+30구) 27,000원 → 21,900원(19%%) · 무료배송 · 식품 (12/21 %s 카카오 캘린더 12/22 식품 탭 신규 확인)" % STAMP[11:],
    "url": "https://shoppinglive.kakao.com/live/63232",
    "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20251027134243_2ee8f284f34d446598c499ddc427b6c5.jpg?type=thumb&opt=R1080x1080",
}
assert not any(l['id'] == new_live['id'] or l['url'] == new_live['url'] for l in d['lives']), new_live['id']
d['lives'].append(new_live)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

assert len(d['lives']) == 130, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past
assert all('2026-12-21' <= l['date'] <= '2026-12-28' for l in d['lives'])
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('earliest live now:', earliest['id'], earliest['date'], earliest['time'], earliest['title'][:50])

# ---- 보존 필드 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

d['updatedAt'] = NOWISO

# ---- 최종 검증 ----
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    assert (now - a).total_seconds() / 3600 < 72, (x['id'], x['addedAt'])
    if x.get('was'):
        assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'], round((x['was'] - x['price']) / x['was'] * 100))
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(sorted(Counter(x['cat'] for x in d['deals']).items(), key=lambda kv: -kv[1])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
