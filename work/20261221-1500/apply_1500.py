# -*- coding: utf-8 -*-
import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1500'
PATH = '/workspace/subak-hotdeal/deals.json'
KST = datetime.timezone(datetime.timedelta(hours=9))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1500_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 15, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 26 and len(set(targets)) == 26
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 26, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 26}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 11:04' for x in sel)

# ---- 72시간 규칙: 이번 회차 도래 0건 (다음 도래 18:10 2건) ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [x['id'] for x in expired])
assert expired == [], [x['id'] for x in expired]
oldest = min(d['deals'], key=lambda x: x['addedAt'])
print('oldest addedAt', oldest['id'], oldest['addedAt'], round((now - datetime.datetime.fromisoformat(oldest['addedAt'])).total_seconds() / 3600, 2), 'h')
nxt = sorted(d['deals'], key=lambda x: x['addedAt'])[:4]
for o in nxt:
    print('  next', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---- 유지 26건: 오늘의집 26 ----
kept = 0
for x in sel:
    i = x['id']
    v = ver[i]
    assert str(v['status']) == '200', (i, v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
    assert v['sold_word'] is False, (i, v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (i, live, x['price'])
    assert reg == x['was'], (i, reg, x['was'])
    calc = (reg - live) / reg * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], calc)
    x['sourceNote'] += (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                        % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['checked'] = STAMP
    kept += 1
assert kept == 26, kept
print('kept', kept)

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
assert sorted(r[0] for r in removed) == ['lv-20261221-1500-3'], removed

new_lives = [
 {'id': 'lv-20261222-2123560', 'date': '2026-12-22', 'time': '12:00', 'platform': '네이버 쇼핑라이브',
  'title': '[아이하이] 잠 못자는 우리 아이 건강 챙기기',
  'tag': '구매인증 N포인트 3천원!',
  'note': '아이하이 · 아이하이 우리아이 12종 눈건강 영양소 아이눈퓨 30포, 4개 256,000원 → 139,600원(45%) · 배송비 3,000원 · 아이하이 스토어 (12/21 15:03 네이버 캘린더 dc:2 푸드 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2123560',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMTdfMjc3/MDAxNzk3NDY2MzI4NDQz.3qesxB4lCfeLnApX46_Hd-Wp4Ek6OQ1Mue3wLphlYKkg.XZ6tgjxFf4Q7ctCZIQZo1BFIKoB0jmlHXnTz5_hJleQg.PNG/image.png?type=w600_q90'},
 {'id': 'lv-20261228-2094022', 'date': '2026-12-28', 'time': '09:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍]12월 농협안심한우 라이브',
  'tag': '농협안심한우 LIVE 특가!',
  'note': '농협안심한우 · 농협안심한우 1등급 한우 등심 골라 담기 소고기 선물세트 61,900원 → 28,900원(53%) · 무료배송 · 안심한우축산 (12/21 15:03 네이버 캘린더 dc:2 푸드 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2094022',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMjFfMTA0/MDAxNzk3ODI2NDA4NzM0.EkX7LUWBL2pEsUke_nDc73HrPcIEZnyuTyFwNNyVsMwg.l_ClSW26UOxxSQLfK1wmKEYeQMtlRJL6fXphfxPCkokg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261228-63215', 'date': '2026-12-28', 'time': '17:15', 'platform': '카카오 쇼핑라이브',
  'title': '난각번호 1번 유정란 20구 역대급 특가!!',
  'tag': '라이브 중 추첨 이벤트 진행',
  'note': '신선하랑 · 자연방사 난각번호 1번 무항생제 유정란 20구 에어캡 안전포장 20,000원 → 10,900원(45%) · 무료배송 · 식품 (12/21 15:03 카카오 캘린더 12/28 식품 탭 신규 확인)',
  'url': 'https://shoppinglive.kakao.com/live/63215',
  'image': 'https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20260803135627_e5b32edd2d6846438226970497bd3f53.jpg?type=thumb&opt=R1080x1080'},
]
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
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
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
