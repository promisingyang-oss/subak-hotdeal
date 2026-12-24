# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1700'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 17, 10, tzinfo=KST):
    sys.exit('too early (before 17:10)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1700_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 13:19 group, 25 items (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] == '2026-12-24 13:19' for x in sel)
assert all(x['source'] == '오늘의집' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 13:19']
assert len(group) == 25 and set(group) == tset, group

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 3 * 3600]
print('next due <=3h:', soon)

# ---------- 3) verify 25 targets: all kept ----------
kept = []
for x in sel:
    i = x['id']
    v = oh[i]
    assert v['status'] == 200, (i, v.get('status'))
    assert int(v['price']) == x['price'], (i, v['price'], x['price'])
    assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
    assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
    assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
    kept.append(i)
assert len(kept) == 25
print('kept verified:', len(kept))

# update sourceNote + checked for kept targets
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
    txt = '12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ','))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) lives: remove started broadcasts (<= NOW), add 4 new Naver lives ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 0, [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

new_lives = [
    {
        "id": "lv-20261229-2087314",
        "date": "2026-12-29",
        "time": "10:30",
        "platform": "네이버 쇼핑라이브",
        "title": "[단 90분] 2026 올해 마지막 ~50% 특가 라이브🔥",
        "tag": "라이브 최대 50% 할인 · 장바구니 최대 1만 원 추가 할인 · 카드사 최대 5만 원 할인 · 선착순 사은품 증정",
        "note": "코코지하우스 · 12/29(화) 오전 10시 30분, 단 90분 진행 · 라이브 최대 50% 할인 + 장바구니 최대 1만 원 추가 할인 + 카드사 최대 5만 원 할인 · 퍼펙트 패키지: 코코지 하우스+아띠 8종 세트 23만 원대(라이브 할인+라이브 전용 쿠폰 1만 원+카드사 5% 할인 최대 5만 원) · 첫구매 추천 첫시작 아띠 세트: 코코지 하우스+필수 아띠 2종(라이브 할인+라이브 쿠폰 1만 원, 선착순 30개 아띠 세트 25% 할인) · 아띠 4종 세트·다다익선 아띠 세트(라이브 전용 쿠폰 5천 원) · 선착순 50개 코코지 하우스 집 꾸미기 스티커 무료 증정 · 선착순 100개 꼬마버스 타요 아띠 1만 원대 · 선착순 50개 인기 아띠 페파피그+설화 지킴이 바로 아띠 특가 세트 · 선착순 100개 탐험가 브레이니 아띠 최대 혜택가 11,900원(최대 50% 할인) · 아띠 무조건 1천 원 할인+4개 이상 구매 시 3천 원 중복 할인 · 오늘의 아띠 x2배 최대 30% 특가(페파피그·핑크퐁·눈사람 노엘·자장자장 그루비·공룡친구 프릴로·연주가 노벨·또박또박 채티·모험가 노벨) · 방송 끝나면 혜택 종료 · 12/24 {HM} 네이버 캘린더 12/29 키즈(dc:6) 신규 확인 · 예고 페이지 판독".replace("{HM}", CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2087314",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjRfMTUg/MDAxNzk4MDgyMTk0NTUy.wDq7wIvDJcMtxOmhll4HawSwDc5NTxDvDk6DLRVM2GUg.RGctdm9vU-pEZ_PNDsClNevyC9Gn0ErDkBClC1LmJRMg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261229-2119615",
        "date": "2026-12-29",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "퍼플 리딩특공대 ver.2.0 라이브",
        "tag": "리딩특공대 ver.2.0 풀세트 35%(923,400→599,000원) · 풀세트+홀라이브러리 세트 45%(2,813,400→1,539,000원) · 파닉스 온라인스쿨 영상 120편 증정",
        "note": "스마트북몰 · 퍼플 리딩특공대 ver.2.0 교재 풀세트 특별 라이브(예고 제목 「새해 첫 주, 아이 책상 위에 첫 영어책」) · 12/29(화) 오전 11시 · 2026 대한민국 우수기업대상 온라인 영어 교육 부문 '우수교육대상' 수상 · 리딩특공대 ver.2.0 풀세트(총 308권): 정상가 923,400원 → 행사가 599,000원(35%), 파닉스 온라인스쿨 영상 120편+아크릴 도서박스+버니스티커 증정, 선착순 30명 퍼플 라미 사프 증정 · 리딩특공대 ver.2.0 풀세트+홀라이브러리 풀세트: 정상가 2,813,400원 → 행사가 1,539,000원(45%), 팜펜프라임 64G+파닉스 온라인스쿨 영상 120편+아크릴 도서박스+버니스티커 증정(퍼플 디코더블 리더스 120권 세트·퍼스트 리틀 리더스 A~G&H·퍼스트 리틀 코믹스 A&B~E&F·홀라이브러리 레드+옐로우+블루) · 홀라이브러리 풀세트: 정상가 1,890,000원 → 행사가 939,000원(50%, 퍼플 장우산 증정) · 팜펜프라임 64G: 정상가 298,000원 → 행사가 149,000원(50%) · 디코더블리더스 120권+영상 포함: 정상가 590,400원 → 행사가 459,000원(22%, 아크릴 도서박스+버니스티커 증정) · 다이나마이트 디코더블 리더스 G1/G2+영상 포함: 정상가 341,900원 → 행사가 269,000원(21%) · 다이나마이트 디코더블 리더스 GK+영상 포함: 정상가 145,100원 → 행사가 109,000원(25%) · 크랜트리 디코더블 리더스+영상 포함: 정상가 103,400원 → 행사가 79,000원(24%) · 퍼스트 리틀 리더스: 정상가 262,320원 → 행사가 169,000원(36%) · 퍼스트 리틀 코믹스: 정상가 160,680원 → 행사가 99,000원(38%) · 12/24 {HM} 네이버 캘린더 12/29 키즈(dc:6) 신규 확인 · 예고 포스터 판독".replace("{HM}", CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2119615",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTVfMTYx/MDAxNzk3MzI2NzQ1OTkz.FSWMXueBs8u2DruVJikR1xiu6J2RmcHWXPtyVNfZ95og.gLgqreu4TBvZcG4qhnYwJMCiP9dwwfDWhNE9wJsaYngg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261230-2095904",
        "date": "2026-12-30",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍데이즈] 12월 연어파티 ~35% 할인💖",
        "tag": "연어 특가 ~35% 할인 · 구매인증 이벤트 · 소통왕 이벤트",
        "note": "바른씨 · 연어 블루밍 · 1. 특가: 딥스킨 500g 22,900원 · 생연어 몸뱃살 500g 28,900원 · 숙성연어 몸뱃살 500g 30,900원 (~ 목요일 오후 3시까지) · 2. 구매인증 10명: 델리씨 데리야키 훈제굴 85g(5명)·델리씨 매콤 칠리 훈제굴 85g(5명) · 3. 소통왕 10명: 바른씨 3천원 쿠폰(10명) 증정 · 12/24 {HM} 네이버 캘린더 12/30 푸드(dc:2) 신규 확인 · 예고 페이지 판독".replace("{HM}", CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2095904",
        "image": "https://g-selected.pstatic.net/MjAyNjExMTFfMTcy/MDAxNzk0Mzg0NTEyOTc5.bQUqp8tQeW1v2lv5ddB-RQVDOkXiqrzyASplyA-CTRQg.QW9wgcnQNeNzvizDOjfi0mkScEJKgQw64yJ2793ORFIg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261231-2108895",
        "date": "2026-12-31",
        "time": "10:00",
        "platform": "네이버 쇼핑라이브",
        "title": "BYE 2026 LIVE❤️ 놓치면 아쉬운 팸퍼스 연말 라스트 특가!",
        "tag": "체감할인 최대 45% · 베스트셀러 체감가 35% 할인 · 멤버십 맘키즈클럽 첫 구매 50% 할인(최대 1만원)",
        "note": "팸퍼스공식몰 · BYE 2026 LIVE! 12/31(목) 오전 10시 · 체감할인 최대 45% · 엔젤브리즈 팬티형(100% 통기성 소재·흡수포켓+다리 샘방지·3중 Dry Lock) · 터치 오브 네이처 팬티(100% 오가닉 순면) · 엔젤 에어차차(100% 에어메쉬) · 터치오브네이처 썸머팬티 2026(100% 에어메쉬) · 네이버X팸퍼스 멤버십 맘키즈클럽: 팸퍼스 첫 구매 50% 할인(최대 1만원), 전상품 구매 시 10% 적립 · 베스트셀러 모아모아 체감가 35% 할인 · 팬티형 기저귀 구매 시 N Point 최대 ~4% 적립 · 행운의 구매자 이벤트: 3박스 이상 구매자 중 다이슨 에어스무스 스타일링 브러쉬(1명) · 구매인증 이벤트: 백미당 모바일 상품권 5천원권(20명) · 12/24 {HM} 네이버 캘린더 12/31 키즈(dc:6) 신규 확인 · 예고 페이지 판독".replace("{HM}", CHECKED[11:]),
        "url": "https://shoppinglive.naver.com/livebridge/2108895",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjRfNDQg/MDAxNzk4MDkwNTI2NTM4.cKN4LkBRpfewPzJfPCFcdZsuYHSD5H6xaF7DSByMIJ8g.2bWxRqsKPlyTnN0OK76bSLMZaySQXeSCWaJOHOeOAE8g.JPEG/image.jpg?type=w600_q90",
    },
]
existing_ids = {l['id'] for l in d['lives']}
existing_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in existing_ids, nl['id']
    assert nl['url'] not in existing_urls, nl['url']
    assert nl['image'], nl['id']

for nl in sorted(new_lives, key=lambda x: (x['date'], x['time'])):
    ins = 0
    for i, l in enumerate(d['lives']):
        if (l['date'], l['time']) <= (nl['date'], nl['time']):
            ins = i + 1
    d['lives'].insert(ins, nl)
    print('inserted', nl['id'], 'at', ins)

keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

d['updatedAt'] = STAMP

# ---------- 5) validations ----------
deals = d['deals']
assert len(deals) == 100, len(deals)
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert len({x['name'] for x in deals}) == 100
assert all(x.get('image') for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
for x in deals:
    if x['was'] and x.get('disc') is not None:
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, x['id']
for x in deals:
    assert datetime.datetime.fromisoformat(x['addedAt']) > NOW - datetime.timedelta(hours=72), x['id']
for k in ['note', 'weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k

for old in backup['deals']:
    if old['id'] in tset:
        cur = next(x for x in deals if x['id'] == old['id'])
        a = dict(old); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, old['id']
        assert cur['checked'] == CHECKED, old['id']
        assert cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('→ 유지'), old['id']
        assert cur['sourceNote'].count(' · ') == old['sourceNote'].count(' · ') + 1, old['id']
    else:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur == old, old['id']

old_lives = [l for l in backup['lives']]
newids = {'lv-20261229-2087314', 'lv-20261229-2119615', 'lv-20261230-2095904', 'lv-20261231-2108895'}
assert [l['id'] for l in d['lives'] if l['id'] not in newids] == [l['id'] for l in old_lives]
assert len(d['lives']) == 60, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 60
assert len({l['url'] for l in d['lives']}) == 60
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])

c = collections.Counter(x['checked'] for x in deals)
print('checked dist:', dict(sorted(c.items())))
print('sources:', dict(collections.Counter(x['source'] for x in deals)))
print('cats:', dict(collections.Counter(x['cat'] for x in deals)))
ld = collections.Counter(l['date'] for l in d['lives'])
print('live dates:', dict(sorted(ld.items())))
print('live platforms:', dict(collections.Counter(l['platform'] for l in d['lives'])))

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({
    'checked': CHECKED, 'stamp': STAMP, 'kept': kept,
    'removed_lives': [l['id'] for l in past], 'added_lives': [nl['id'] for nl in new_lives],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
