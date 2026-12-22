# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261223-0000'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
SHORT = NOW.strftime('%m/%d %H:%M')  # e.g. 12/23 00:10

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0000_1223.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions: 28건 (20:04 구간) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 28, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 28}, Counter(x['source'] for x in sel)

kept = []
for x in sel:
    i = x['id']; v = oh[i]
    assert v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']) and str(v['reg']) == str(x['was']), (i, v, x['price'], x['was'])
    assert abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0, (i, x['disc'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)
    kept.append(i)
assert len(kept) == 28 and set(kept) == tset

# ---------- 2) apply checked + sourceNote for 28 kept ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    v = oh[i]
    txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) 72시간 규칙 ----------
expired = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', expired)
assert expired == [], expired
o = min(d['deals'], key=lambda x: x['addedAt'])
print('  oldest', o['id'], o['addedAt'], round((NOW - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 3), 'h',
      '-> due', (datetime.datetime.fromisoformat(o['addedAt']) + datetime.timedelta(hours=72)).strftime('%m-%d %H:%M'))
print('  next due hours left:', round((datetime.datetime.fromisoformat(o['addedAt']) + datetime.timedelta(hours=72) - NOW).total_seconds() / 3600, 2))

# ---------- 4) lives: 지난 방송 제거 (<= CHECKED) ----------
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past))
assert past == [], past

# ---------- 5) 신규 라이브 5건 (12/30 개막분) ----------
new_lives = [
    {
        "id": "lv-20261230-62865",
        "date": "2026-12-30",
        "time": "10:00",
        "platform": "카카오 쇼핑라이브",
        "title": "농협안심한우 연말특가 구이부터 보신세트까지",
        "tag": "주문인증 기프티콘 전원 증정",
        "note": "농협안심한우 · 농협안심한우 1++등급 '투뿔 스페셜 구이' 한우세트 1kg(등심400g+채끝300g+안심150g+갈비살150g) 158,000원 · 무료배송 (12/23 %s 카카오 캘린더 12/30 식품 탭 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.kakao.com/live/62865",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209132748_18cd784c3a0e414ebeefe27e1ba55504.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261230-63173",
        "date": "2026-12-30",
        "time": "10:00",
        "platform": "카카오 쇼핑라이브",
        "title": "몽디에스X카카오 쟁쟁한특가 라이브!",
        "tag": "라이브 단독 & 최대 49%",
        "note": "몽디에스 · 몽디에스 신생아 유아 겨울 완벽보습 영양듀오 아토로션 2개+아토크림 2개+아토로션 튜브형 1개 추가증정 117,000원 · 무료배송 (12/23 %s 카카오 캘린더 12/30 키즈 탭 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.kakao.com/live/63173",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261218152700_9142e4c26a6b4d8cb5f8e2b64758e813.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261230-2138598",
        "date": "2026-12-30",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "크림하우스👋굿바이 2026! 올해 마지막 혜택 프리2S&베이비룸",
        "tag": "⭐ 라이브 단독특가 · 알림받기 1만원 쿠폰 · 무료배송",
        "note": "CREAMHAUS · 크림하우스 프리2S 베이비룸 세트 280x210 층간소음방지 유아 아기 거실 놀이방 매트 1,636,000원 → 949,000원(41%%) · 상품 4종 (12/23 %s 네이버 캘린더 dc:6 키즈 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2138598",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjFfNTYg/MDAxNzk3ODIxNzc2NTg3.1_E2dtlJINK-YQeKVJ-lmkTotv-qQ1x2i8Dg0T6Car0g.fDEiR07v1-eC4b_BXEJGtzRTDA3BBp7_dc0r3H4GU0gg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261230-2139214",
        "date": "2026-12-30",
        "time": "20:30",
        "platform": "네이버 쇼핑라이브",
        "title": "연말연초 선물은 핀카듀에르나스 ~46% 할인+증정까지",
        "tag": "혜택플러스(12/31 11:00까지) · 구매금액대별 사은품 증정",
        "note": "컬리N마트 · 핀카듀에르나스(컬리 스페인 올리브 농장 올리브오일 브랜드) 라이브 특가 ~46%% 할인 + 구매금액대별 사은품 증정(가격 방송 중 공개) · 혜택플러스(12/31 11:00까지) · 12/23 %s 네이버 캘린더 dc:2 푸드 신규 확인" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2139214",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjFfMTE3/MDAxNzk3ODQyNzY0NDI4.uFyWkTfbTWwOVp6SWoas_NBK9zjnuXz2AIMXr1AhXqwg.PwRdu1quE5fMYUtjnMJphsNtz63wV_ZkHykr9N6D0M4g.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261230-63123",
        "date": "2026-12-30",
        "time": "20:30",
        "platform": "카카오 쇼핑라이브",
        "title": "매일 \"구운계란\" 단백질챙기기 새해엔 건강한 습관 시작!",
        "tag": "구매인증이벤트",
        "note": "단골아저씨 · [기습특가!] 구운계란 무항생제 대란 30구+조미소금 훈제계란 쫄깃촉촉 3주간숙성+24시간구운란 해썹인증 42,900원 → 톡딜 10,900원 · 무료배송 (12/23 %s 카카오 캘린더 12/30 식품 탭 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.kakao.com/live/63123",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261217144332_652a3b8075954a6bad328aab6312a1df.jpg?type=thumb&opt=R1080x1080",
    },
]
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

# ---------- 6) 보존·최종 검증 ----------
for k in ['weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    if x.get('was'):
        assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'])
assert all(x['checked'] <= CHECKED for x in d['deals'])
for k in range(len(backup['deals'])):
    a0, b0 = d['deals'][k], backup['deals'][k]
    assert a0['id'] == b0['id']
    if a0['id'] not in tset:
        assert a0 == b0, a0['id']
    else:
        assert a0['price'] == b0['price'] and a0['was'] == b0['was'] and a0['disc'] == b0['disc'], a0['id']
        assert a0['checked'] == CHECKED and a0['sourceNote'].startswith(b0['sourceNote'] + ' · '), a0['id']
        assert {k2: v2 for k2, v2 in a0.items() if k2 not in ('checked', 'sourceNote')} == \
               {k2: v2 for k2, v2 in b0.items() if k2 not in ('checked', 'sourceNote')}, a0['id']

# lives: existing 80 untouched (order preserved), 5 new appended
assert len(d['lives']) == 85, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 85 and len({l['url'] for l in d['lives']}) == 85
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
newids = {nl['id'] for nl in new_lives}
assert [l for l in d['lives'] if l['id'] not in newids] == backup['lives']
assert set(l['id'] for l in d['lives']) - set(l['id'] for l in backup['lives']) == newids
# inserted in date/time order
assert [ (l['date'], l['time']) for l in d['lives'] ] == sorted((l['date'], l['time']) for l in d['lives'])
assert not [x for x in d['deals'] if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]

json.dump(d, open('/workspace/subak-hotdeal/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied checked', CHECKED, 'updatedAt', STAMP, 'deals', len(d['deals']), 'lives', len(d['lives']))
print(Counter(x['checked'] for x in d['deals']))
print(Counter(x['source'] for x in d['deals']))
print(Counter(x['cat'] for x in d['deals']))
print('lives by date:', sorted(Counter(l['date'] for l in d['lives']).items()))
print('lives by platform:', Counter(l['platform'] for l in d['lives']))
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('next live:', earliest['date'], earliest['time'], earliest['platform'], earliest['title'])

# ---------- 7) build & EMBEDDED check ----------
r = subprocess.run([sys.executable, 'build.py'], cwd='/workspace/subak-hotdeal', capture_output=True, text=True)
print('build rc', r.returncode, r.stdout.strip()[-300:], r.stderr.strip()[-300:])
html = open('/workspace/subak-hotdeal/index.html', encoding='utf-8').read()
m = re.search(r'const EMBEDDED\s*=\s*(\{.*?\});\s*\n', html, re.S)
if not m:
    m = re.search(r'EMBEDDED\s*=\s*(\{.*\})', html)
assert m, 'EMBEDDED not found'
emb = json.loads(m.group(1))
assert emb == d, 'EMBEDDED mismatch'
print('EMBEDDED matches deals.json:', len(emb['deals']), len(emb['lives']), len(emb['weekend']), len(emb['gonggu']), emb['updatedAt'])
