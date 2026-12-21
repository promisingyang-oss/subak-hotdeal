import json, datetime, re, time
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1200'
PATH = '/workspace/subak-hotdeal/deals.json'
# 72시간 경계(2026-12-18T12:10) 도래 이후 적용: 실제 처리 시각이 12:10을 넘기므로 교체 진행
KST = datetime.timezone(datetime.timedelta(hours=9))
t0 = datetime.datetime.now(KST)
if t0.strftime('%Y-%m-%d') == '2026-12-21' and (t0.hour == 12 and t0.minute < 10):
    time.sleep(max(0, (t0.replace(minute=10, second=2, microsecond=0) - t0).total_seconds()))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1200_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
vc = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 12, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 25 and len(set(targets)) == 25
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 25, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 25}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 08:03' for x in sel)

# ---- 72시간 규칙 ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [x['id'] for x in expired])
assert sorted(x['id'] for x in expired) == ['new-20261218-2', 'new-20261218-3'], [x['id'] for x in expired]
oldest = min(d['deals'], key=lambda x: x['addedAt'])
print('oldest addedAt', oldest['id'], oldest['addedAt'], round((now - datetime.datetime.fromisoformat(oldest['addedAt'])).total_seconds() / 3600, 3), 'h')

# ---- 유지 25건 (오늘의집 25) ----
kept = 0
for x in sel:
    i = x['id']
    v = ver[i]
    assert str(v['status']) == '200', (i, v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
    assert v['sold_word'] is False, (i, v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert reg is not None, (i, v)
    assert live == x['price'], (i, live, x['price'])
    assert reg == x['was'], (i, reg, x['was'])
    calc = (reg - live) / reg * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], calc)
    x['sourceNote'] += (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                        % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['checked'] = STAMP
    kept += 1
assert kept == 25, kept
print('kept', kept)

# ---- 교체 2건 (72시간 경과) ----
# 1) new-20261218-2 (G마켓, 유아용품) 엘리펀트 유아욕조 → new-20261221-5 슈너글 국민 아기욕조 (오늘의집 2370468)
d237 = vc['2370468']
assert d237['status'] == 200 and d237['isSoldOut'] is False and d237['isBuyable'] is True, d237
assert d237['price'] == 46900 and d237['was'] == 64000 and d237['disc'] == 26, d237
assert d237['img_status'] == 200 and min(d237['img_size']) >= 640, d237
assert d237['isFreeDelivery'] is True and d237['soldout_word'] is False
assert d237['brand'] == '슈너글' and d237['name'] == '국민 아기욕조(온도감지 배수플러그)'
new5 = {
 'id': 'new-20261221-5',
 'name': '슈너글 국민 아기욕조(온도감지 배수플러그)',
 'brand': '슈너글',
 'price': 46900,
 'was': 64000,
 'disc': 26,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '64,000 → 46,900원(26%) · 무료배송(제주도/도서산간 3,000원) · 사용연령 신생아부터 · 38×60×35cm·1.1kg·9색상 · 온도감지 배수플러그 · 평일 12:00까지 결제 시 오늘출발 · 12/24(목) 이내 도착 99% · 리뷰 257(4.9)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 64,000원 → 46,900원(26%%)'
                ' · 슈너글 국민 아기욕조(온도감지 배수플러그·38×60×35cm·1.1kg·9색상·2020.10 출시)'
                ' · 무료배송(제주도/도서산간 3,000원) · 평일 12:00까지 결제 시 오늘출발(12시 이후 조회 시 내일 출발 표기)·12/24(목) 이내 도착 99%%'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.9·리뷰 257'
                ' · 이미지 og:image HTTP 200·1000×1000(640px 이상)'
                ' · 교체 사유: addedAt 72시간 경과(2026-12-18T12:10)한 엘리펀트 유아욕조(new-20261218-2)를 내려 같은 유아용품 카테고리 새 특가로 대체 등록' % STAMP),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/2370468',
 'refUrl': '',
 'note': '슈너글 국민 아기욕조(온도감지 배수플러그·38×60×35cm). 26% 할인 46,900원, 무료배송, 리뷰 257(4.9).',
 'ages': ['infant'],
 'cat': '유아용품',
 'emoji': '🛁',
 'image': d237['og_image'],
 'addedAt': NOWISO,
}

# 2) new-20261218-3 (G마켓, 기저귀·물티슈) 방그레 라이트 100매 20팩 → new-20261221-6 디어커스 일장백 80매 10팩 (오늘의집 2318486)
d231 = vc['2318486']
assert d231['status'] == 200 and d231['isSoldOut'] is False and d231['isBuyable'] is True, d231
assert d231['price'] == 24900 and d231['was'] == 45900 and d231['disc'] == 45, d231
assert d231['img_status'] == 200 and min(d231['img_size']) >= 640, d231
assert d231['isFreeDelivery'] is True and d231['soldout_word'] is False
assert d231['brand'] == '디어커스' and d231['name'] == '일장백 빅사이즈 캡형 무향 엠보싱 도톰한 아기물티슈 80매 10팩'
new6 = {
 'id': 'new-20261221-6',
 'name': '디어커스 일장백 빅사이즈 캡형 무향 엠보싱 도톰한 아기물티슈 80매 10팩',
 'brand': '디어커스',
 'price': 24900,
 'was': 45900,
 'disc': 45,
 'unitLabel': '1매당', 'unitValue': 31, 'unitBase': 800, 'unitWord': '매',
 'badges': ['무료배송'],
 'condition': '45,900 → 24,900원(45%) · 무료배송(제주도/도서산간 배송 불가) · 80매×10팩(800매)·1매당 31원 · 1팩당 650g · 무향 엠보싱 캡형 · 평일 13:00까지 결제 시 오늘출발 · 12/23(수) 이내 도착 95% · 리뷰 29(4.8)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 45,900원 → 24,900원(45%%)'
                ' · 디어커스 일장백 빅사이즈 캡형 무향 엠보싱 도톰한 아기물티슈 80매×10팩(800매·1팩당 650g)·1매당 31원'
                ' · 무료배송(제주도/도서산간 배송 불가) · 평일 13:00까지 결제 시 오늘출발·12/23(수) 이내 도착 95%%'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.8·리뷰 29'
                ' · 이미지 og:image HTTP 200·1000×1000(640px 이상)'
                ' · 교체 사유: addedAt 72시간 경과(2026-12-18T12:10)한 방그레 라이트 캡형 100매 20팩(new-20261218-3)을 내려 같은 기저귀·물티슈 카테고리 새 특가로 대체 등록' % STAMP),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/2318486',
 'refUrl': '',
 'note': '디어커스 일장백 빅사이즈 캡형 80매 10팩(800매, 1매당 31원). 45% 할인 24,900원, 무료배송, 리뷰 29(4.8).',
 'ages': ['infant', 'toddler'],
 'cat': '기저귀·물티슈',
 'emoji': '🧻',
 'image': d231['og_image'],
 'addedAt': NOWISO,
}

replacements = {'new-20261218-2': new5, 'new-20261218-3': new6}
for old_id, new in replacements.items():
    idx = [k for k, x in enumerate(d['deals']) if x['id'] == old_id]
    assert len(idx) == 1, old_id
    d['deals'][idx[0]] = new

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
assert sorted(r[0] for r in removed) == ['lv-20261221-1130', 'lv-20261221-2128004'], removed

bb_tag = '라방 단 1시간 무료배송 · 이월 최대 37% 할인 · 5+1/9+2 이벤트 · 구매인증 타올 증정'
new_lives = [
 {'id': 'lv-20261222-2105369', 'date': '2026-12-22', 'time': '14:00', 'platform': '네이버 쇼핑라이브',
  'title': '❄️겨울 유아내복 최대37%+무배🔥1등 가성비 맛집❄️',
  'tag': bb_tag,
  'note': '베이비붐(BABYBOOM) · 5+1 아기 내복 순면 양면 신생아 실내복 무형광 긴팔 상하 세트 15,900원 → 13,510원(15%) · 14:00~15:00 방송 중 무료배송 · 상하내의·우주복·바디슈트·수면조끼 5+1·9+2 교차 가능 · 구매인증 3명 랜덤 타올 증정 (12/21 12:03 네이버 캘린더 dc:6 키즈 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2105369',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMThfNjkg/MDAxNzk3NTY3MjgwOTc4.DueWzrBs55UV7Tbi0A0Rub8tMrSQUNk0I5eN-4oOzJUg.ORTIB4RMf7dlZRR8gZYvQYKzT7dUnREQtKOrGwmbqbkg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261223-2105370', 'date': '2026-12-23', 'time': '14:00', 'platform': '네이버 쇼핑라이브',
  'title': '❄️겨울 유아내복 최대37%+무배🔥1등 가성비 맛집❄️',
  'tag': bb_tag,
  'note': '베이비붐(BABYBOOM) · 5+1 아기 내복 순면 양면 신생아 실내복 무형광 긴팔 상하 세트 15,900원 → 13,510원(15%) · 14:00~15:00 방송 중 무료배송 · 상하내의·우주복·바디슈트·수면조끼 5+1·9+2 교차 가능 · 구매인증 3명 랜덤 타올 증정 (12/21 12:03 네이버 캘린더 dc:6 키즈 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2105370',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMThfMTIg/MDAxNzk3NTY3Mzc1OTk1.5WO6zkoQ8b16V2imtTrUD5x6XaiY6uBqBm-zi15zwxgg.t-EeYf2sGVK_GBVcadk-PtGqsgn5JBMhNgUrJzPd3dQg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261224-2105372', 'date': '2026-12-24', 'time': '14:00', 'platform': '네이버 쇼핑라이브',
  'title': '❄️겨울 유아내복 최대37%+무배🔥1등 가성비 맛집❄️',
  'tag': bb_tag,
  'note': '베이비붐(BABYBOOM) · 5+1 아기 내복 순면 양면 신생아 실내복 무형광 긴팔 상하 세트 15,900원 → 13,510원(15%) · 14:00~15:00 방송 중 무료배송 · 상하내의·우주복·바디슈트·수면조끼 5+1·9+2 교차 가능 · 구매인증 3명 랜덤 타올 증정 (12/21 12:03 네이버 캘린더 dc:6 키즈 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2105372',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMThfMjk3/MDAxNzk3NTY3NDYyMjY1.8Is-KchUENcSdQjf0UStyjsK-d5nDeEr4fvurDwcGVQg.OqlCLKuSDEYWgKf-OrDAbfbDybHhnn3SHGLYrILGWMUg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261223-2088314', 'date': '2026-12-23', 'time': '09:55', 'platform': '네이버 쇼핑라이브',
  'title': '🎅🏻 HOHOHO! 산타보다 먼저 온 소베맘의 크리스마스 혜택! 🎅',
  'tag': '혜택플러스(12/23 23:59까지) · 소베맘의 크리스마스 선물',
  'note': '소베맘 · 소베맘 4세대 기저귀갈이대 아기 트롤리 H형 기저귀교환대 209,000원 → 139,000원(33%) · 무료배송·오늘출발 · 혜택플러스(12/23 23:59까지) (12/21 12:03 네이버 캘린더 dc:6 키즈 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2088314',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMThfMTk4/MDAxNzk3NTgwOTgxNTcy.QDEr2Iwf4JL6k9QmNLriw53x8YEB2ZhE80xFBXTC5JUg.S-b20jcTau_44nrW36AMJsLsIE0E2qVImgP_-Epp09Qg.PNG/image.png?type=w600_q90'},
]
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

assert len(d['lives']) == 127, len(d['lives'])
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
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
