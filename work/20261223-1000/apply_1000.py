# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261223-1000'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1000_1223.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 26, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 17, '29CM': 8, 'G마켓': 1}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-23 07:19' for x in sel)
# 07:19 그룹의 앞 26건과 정확히 일치하는지
g719 = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 07:19']
assert targets == g719[:26], (targets, g719[:26])

def comma(n):
    return format(n, ',')

# --- 오늘의집 17건 검증 ---
for x in sel:
    if x['source'] != '오늘의집':
        continue
    i = x['id']; v = oh[i]
    assert v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']) and str(v['reg']) == str(x['was']), (i, v, x['price'], x['was'])
    assert abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0, (i, x['disc'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)

# --- 29CM 8건 검증 ---
for x in sel:
    if x['source'] != '29CM':
        continue
    i = x['id']; v = v29[i]
    assert v.get('imp') and v.get('price_raw') == comma(x['price']) + '원', (i, v.get('price_raw'), x['price'])
    assert comma(x['was']) + '원' in (v.get('strike') or []), (i, v.get('strike'), x['was'])
    assert abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0, (i, x['disc'])
    if i == 'new-20261220-a5':
        assert v['soldout'] is True  # 190 사이즈 1개 옵션 일시품절 (이전 회차와 동일)
    else:
        assert v['soldout'] is False, (i, v.get('soldout_ctx'))

for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], v['rev'])
    elif x['source'] == '29CM':
        if i == 'new-20261220-a5':
            txt = '12/23 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·190 사이즈 1개 옵션만 일시품절(SOLD_OUT), 200~240 5개 사이즈 판매중(ON_STOCK) → 유지)' % (
                CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'])
        else:
            txt = '12/23 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·품절 표기 없음) → 유지' % (
                CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'])
    else:  # G마켓 (web_fetch로 직접 확인)
        txt = '12/23 %s 재확인(G마켓 상품 페이지 web_fetch: 9,290원 쿠폰가·기존가 39,600원(76%%) 유지·토토헤로스·무료배송 한진택배·내일 12/24(목) 출발 예정·12/26(토)까지 도착 확률 88%%·제주도 3,000원/도서산간 5,000원·품절 표기 없음) → 유지' % CHECKED[11:]
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# --- 72시간 규칙 ---
expired = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', expired)
assert expired == [], expired
o = min(d['deals'], key=lambda x: x['addedAt'])
due = datetime.datetime.fromisoformat(o['addedAt']) + datetime.timedelta(hours=72)
print('  oldest', o['id'], o['addedAt'], round((NOW - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 3), 'h',
      '-> due', due.strftime('%m-%d %H:%M'), 'left h', round((due - NOW).total_seconds() / 3600, 2))
print('  due counts:', Counter(x['addedAt'][:16] for x in d['deals'] if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 60 * 3600))

# --- 라이브: 지난 방송 제거 ---
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past))
for l in sorted(past, key=lambda x: (x['date'], x['time'])):
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:50])
d['lives'] = [l for l in d['lives'] if l['date'] + ' ' + l['time'] > CHECKED]

# --- 라이브: 신규 5건 보충 (네이버 캘린더 dc:6 키즈 / dc:2 푸드) ---
new_lives = [
    {
        "id": "lv-20261224-2116843",
        "date": "2026-12-24",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "✨꿈비와 함께 하는 라이브 ✨",
        "tag": "혜택플러스(12/24 23:59까지) · 라이브 특가 방송",
        "note": "꿈비스토어 · 리코코 층간소음매트 아기 거실 유아 놀이방 더블원피스 폴더 매트 252x200 750,000원 → 430,000원(42%) · 무료배송 · 상품 15종 (12/23 {T} 네이버 캘린더 dc:6 키즈 신규 확인)".replace('{T}', CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2116843",
        "image": "https://g-selected.pstatic.net/MjAyNjA2MTZfMjQ3/MDAxNzgxNTkzODUxNDg0.JR1A_4AevaYMPMAUP2MzS7koC2ZvCf7sMRF8E_S5czcg._wzvqFzmK1Dfi-gJqxVvAjc-5ODqBPrih6HHb5xSVzEg.JPEG/image.jpg",
    },
    {
        "id": "lv-20261228-2139040",
        "date": "2026-12-28",
        "time": "17:00",
        "platform": "네이버 쇼핑라이브",
        "title": "🎁 올 한 해의 사랑에 보답하는 기장끝집 연말 감사제",
        "tag": "가격 할인 혜택 · 5팩 이상 무료배송 · 구매인증 이벤트",
        "note": "기장끝집 · [기장끝집] 오직 전복죽 전복내장 간편 영양식 아침식사대용 유동식 1팩 196g 36,000원 → 30,000원(16%) · 상품 12종 (12/23 {T} 네이버 캘린더 dc:2 푸드 신규 확인)".replace('{T}', CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2139040",
        "image": "https://g-selected.pstatic.net/MjAyMjAzMTdfMTA5/MDAxNjQ3NDk5MzIwNTQx.44vazzOZcLFlsvvt7bvxSGFnEh2uaUGym-0PL6iXRtQg.2Omjc6xDiYNPinpiU5B_siCGkz0NfjRkCxeNsywxbdMg.JPEG/image.jpg",
    },
    {
        "id": "lv-20261229-2107577",
        "date": "2026-12-29",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[러베] 새해 에디션 출시 기념 라이브",
        "tag": "러베 12월 라이브 · 새해 에디션 출시 기념",
        "note": "러베 · [보습 3종] 러베 고보습 크림 150ml 2개+세라마이드 로션200ml 1개 35,400원 · 무료배송 · 상품 65종 (12/23 {T} 네이버 캘린더 dc:6 키즈 신규 확인)".replace('{T}', CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2107577",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjJfMjY0/MDAxNzk3OTI2MjA0NDAz.66bt2dBWHWoQVsATKO6F6I_IK3_kK_JvU5D-y03fdR4g.vQ9iub65fGJoSwoyNirdkZEJRV-Mt8gYRBqCyHohwZ8g.JPEG/image.jpg",
    },
    {
        "id": "lv-20261229-2139673",
        "date": "2026-12-29",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "굿바이 2026✨ 구매 전원 사은품+40만원 경품! 푸쉬카 3종",
        "tag": "최대 3만원 라이브 쿠폰 · 구매자 전원 바퀴커버 증정 · 40만원 트라이크 추첨",
        "note": "파파야나인 · 파파야나인 9세대 벤츠 지바겐 무소음 푸쉬카 붕붕카 아기자동차 368,000원 · 상품 5종 (12/23 {T} 네이버 캘린더 dc:6 키즈 신규 확인)".replace('{T}', CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2139673",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjJfNTcg/MDAxNzk3ODk5MjQ3NTc5.9bpVlxj-yrvF5p0dRI3fF3CTQMI41yufy0BMosONM80g.XZVWG_-Vwpqq5H5u2_4olaUorfUm8jA5sWKVn-o1F0Ag.JPEG/image.jpg",
    },
    {
        "id": "lv-20261229-2139027",
        "date": "2026-12-29",
        "time": "18:00",
        "platform": "네이버 쇼핑라이브",
        "title": "🍽️ 2026년의 마지막, 훈장골과 함께하는 따뜻한 연말 한상",
        "tag": "라이브 할인 쿠폰(1,000원) · 구매인증 이벤트",
        "note": "훈장골 · [훈장골] 명장 한우 사골곰탕 밀키트 집밥 간편식 캠핑 6개 48,000원 → 22,000원(54%) · 무료배송 · 상품 2종 (12/23 {T} 네이버 캘린더 dc:2 푸드 신규 확인)".replace('{T}', CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2139027",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjJfMjQx/MDAxNzk3OTE2NzEzMjUz.AI_S4nx6x3wynILG8CCciP8cD1Zu7bpLsBhvPXj6afQg.jJiScL6Fh7spPsropaBYWkEGRcQ4OHSIDL7MnS-Iiesg.PNG/image.png",
    },
]
assert len(past) == 9, len(past)
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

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

# lives assertions
assert len(d['lives']) == 81, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 81 and len({l['url'] for l in d['lives']}) == 81
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
# 기존 라이브는 지난 9건 제거 외에 변형 없음
kept = [l for l in backup['lives'] if l['date'] + ' ' + l['time'] > CHECKED]
assert kept == [l for l in d['lives'] if not l['id'].startswith('lv-20261224-2116843') and
                l['id'] not in ('lv-20261228-2139040', 'lv-20261229-2107577', 'lv-20261229-2139673', 'lv-20261229-2139027')]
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
print('new lives:', [l['id'] for l in new_lives])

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
