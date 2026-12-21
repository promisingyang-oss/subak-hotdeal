# -*- coding: utf-8 -*-
import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1300'
PATH = '/workspace/subak-hotdeal/deals.json'
KST = datetime.timezone(datetime.timedelta(hours=9))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1300_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = json.load(open(W + '/verify29.json', encoding='utf-8'))
vc = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 13, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 22 and len(set(targets)) == 22
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 22, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 12, '29CM': 7, 'G마켓': 3}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 09:14' for x in sel)

# ---- 72시간 규칙: 이번 회차 도래 0건 (다음 도래 17:10 3건) ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [x['id'] for x in expired])
assert expired == [], [x['id'] for x in expired]
oldest = min(d['deals'], key=lambda x: x['addedAt'])
print('oldest addedAt', oldest['id'], oldest['addedAt'], round((now - datetime.datetime.fromisoformat(oldest['addedAt'])).total_seconds() / 3600, 2), 'h')

ver29by = {r['id']: r for r in ver29}
byid = {x['id']: x for x in d['deals']}
REPLACE = {'new-20261220-a3', 'new-20261218-4', 'new-20261218-5', 'new-20261218-6'}

def won(s):
    return int(re.sub(r'[^0-9]', '', s))

# ---- 유지 18건: 오늘의집 12 · 29CM 6 (a4 인하 반영, a5 일시품절 옵션 갱신) ----
kept = 0
for x in sel:
    i = x['id']
    if i in REPLACE:
        continue
    if x['source'] == '오늘의집':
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
    elif x['source'] == '29CM':
        r = ver29by[i]
        assert 'error' not in r, (i, r)
        pr = won(r['price_raw'])
        strike = r['strike'][0] if r['strike'] else None
        assert strike and won(strike) == x['was'], (i, strike, x['was'])
        if i == 'new-20261220-a4':
            # 가격 인하: 39,870원(50%) → 33,070원(58%)
            assert x['price'] == 39870 and x['was'] == 79000 and x['disc'] == 50, (i, x['price'])
            assert pr == 33070, (i, pr)
            assert round((79000 - 33070) / 79000 * 100) == 58
            x['price'] = 33070; x['disc'] = 58
            x['condition'] = '79,000 → 33,070원(58%) · 무료배송(제주/도서 3,000원 추가) · 사이즈 120~160'
            x['note'] = '예일 키즈 핸섬댄 경량 패딩 점퍼 A6F025(120~160). 58% 할인 33,070원, 무료배송.'
            x['sourceNote'] += (' · 12/21 %s 재확인(29CM 화면 표시가 39,870원 → 33,070원(50%%→58%%)으로 인하·정가 79,000원'
                                '·옵션 20개 모두 ON_STOCK·품절 표기 없음) → 인하 반영해 유지' % STAMP[11:])
            x['checked'] = STAMP
            kept += 1
            print('PRICE DOWN', i, 39870, '->', 33070)
        else:
            assert pr == x['price'], (i, pr, x['price'])
            if i == 'new-20261220-a5':
                # 일부 옵션만 일시품절(190·200 SOLD_OUT, 210~240 ON_STOCK) → 유지, 상태 문구 갱신
                assert r['soldout'] is True, (i, r['soldout'])
                assert pr == 55590 and x['was'] == 109000 and x['disc'] == 49
                x['condition'] = '109,000 → 55,590원(49%) · 무료배송(제주/도서 3,000원 추가) · 리뷰 3(4.5) · 사이즈 190~240 · 일부 사이즈(190·200) 일시품절'
                x['sourceNote'] += (' · 12/21 %s 재확인(29CM 화면 표시가 55,590원·정가 109,000원(49%%) 유지'
                                    '·일부 옵션 일시품절(사이즈 190·200 SOLD_OUT·나머지 210~240 4개 ON_STOCK)·상품 판매중) → 유지' % STAMP[11:])
            else:
                assert r['soldout'] is False, (i, r['soldout'])
                x['sourceNote'] += (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·상품 재고 ON_STOCK(frontItemStockStatus)·품절 표기 없음) → 유지'
                                    % (STAMP[11:], format(pr, ','), format(x['was'], ','), x['disc']))
            x['checked'] = STAMP
            kept += 1
    else:
        raise AssertionError(i)
assert kept == 18, kept
print('kept', kept)

# ---- 교체 4건 (가격 인상) : 모두 키즈 카테고리 새 특가 ----
# 1) new-20261220-a3 (29CM 키즈, 오프아워 잠옷 33,900 → 38,980) → new-20261221-7 엘라운지 주니어 체크 극세사 파자마 (오늘의집 3873343)
c7 = vc['3873343']
assert c7['status'] == 200 and c7['isSoldOut'] is False and c7['isBuyable'] is True, c7
assert c7['price'] == 24900 and c7['was'] == 34900 and c7['disc'] == 28, c7
assert c7['img_status'] == 200 and min(c7['img_size']) >= 640, c7
assert c7['isFreeDelivery'] is True and c7['soldout_word'] is False
assert c7['brand'] == '엘라운지' and c7['name'] == '주니어 체크 극세사 파자마 수면 잠옷 세트 여아 남아 키즈 홈웨어'
new7 = {
 'id': 'new-20261221-7',
 'name': '엘라운지 주니어 체크 극세사 파자마 수면 잠옷 세트 여아 남아 키즈 홈웨어',
 'brand': '엘라운지',
 'price': 24900,
 'was': 34900,
 'disc': 28,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '34,900 → 24,900원(28%) · 무료배송(제주도/도서산간 5,000원) · 3~8세·S~2XL·4컬러(블루그레이·올리브·핑크·핑크브라운) · 평일 12:00까지 결제 시 오늘출발 · 12/23(수) 이내 도착 99% · 리뷰 5(5.0)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 34,900원 → 24,900원(28%%)'
                ' · 엘라운지 주니어 체크 극세사 파자마 수면 잠옷 세트(사용연령 3~8세·폴리에스터90%%+스판10%%·S~2XL·4컬러)'
                ' · 무료배송(제주도/도서산간 5,000원) · 평일 12:00까지 결제 시 오늘출발(13시 이후 조회 시 내일 출발 표기)·12/23(수) 이내 도착 99%%'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 5·스크랩 7'
                ' · 이미지 og:image HTTP 200·1000×1000(640px 이상)'
                ' · 교체 사유: 29CM 오프아워 [2SET] 버터크림 키즈 긴팔 잠옷 세트(new-20261220-a3)가 33,900원 → 38,980원(56%%→50%%)으로 인상돼 내려 같은 키즈 카테고리 새 특가로 대체 등록' % STAMP),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/3873343',
 'refUrl': '',
 'note': '엘라운지 주니어 체크 극세사 파자마 수면 잠옷 세트(3~8세, S~2XL, 4컬러). 28% 할인 24,900원, 무료배송, 리뷰 5(5.0).',
 'ages': ['toddler', 'kids'],
 'cat': '키즈',
 'emoji': '🌙',
 'image': c7['og_image'],
 'addedAt': NOWISO,
}

# 2) new-20261218-4 (G마켓 키즈, 페이퍼플레인키즈 패딩 털 부츠 20,930 → 22,320) → new-20261221-8 베베누보 방수 패딩부츠 (오늘의집 2440557)
c8 = vc['2440557']
assert c8['status'] == 200 and c8['isSoldOut'] is False and c8['isBuyable'] is True, c8
assert c8['price'] == 37900 and c8['was'] == 45900 and c8['disc'] == 17, c8
assert c8['img_status'] == 200 and min(c8['img_size']) >= 640, c8
assert c8['isFreeDelivery'] is True and c8['soldout_word'] is False
assert c8['brand'] == '베베누보' and c8['name'] == '방수 패딩부츠 유아 방한 아기신발'
new8 = {
 'id': 'new-20261221-8',
 'name': '방수 패딩부츠 유아 방한 아기신발',
 'brand': '베베누보',
 'price': 37900,
 'was': 45900,
 'disc': 17,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '45,900 → 37,900원(17%) · 무료배송(제주도/도서산간 3,000원) · 만 2세 이상 · 방수 패딩부츠(2024-10 출시) · 평일 14:00까지 결제 시 오늘출발 · 내일(화) 이내 도착 예정 · 리뷰 35(4.5)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 45,900원 → 37,900원(17%%)'
                ' · 베베누보 방수 패딩부츠 유아 방한 아기신발(만 2세 이상·폴리에스터100%%·2024-10-23 출시)'
                ' · 무료배송(제주도/도서산간 3,000원) · 평일 14:00까지 결제 시 오늘출발·내일(화) 이내 도착 예정'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.5·리뷰 35·스크랩 14'
                ' · 이미지 og:image HTTP 200·1000×1000(640px 이상)'
                ' · 교체 사유: G마켓 아동 패딩 털 부츠(new-20261218-4)가 20,930원 → 22,320원(77%%→76%%)으로 인상돼 내려 같은 키즈 카테고리 새 특가로 대체 등록' % STAMP),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/2440557',
 'refUrl': '',
 'note': '베베누보 방수 패딩부츠(만 2세 이상). 17% 할인 37,900원, 무료배송, 리뷰 35(4.5).',
 'ages': ['toddler', 'kids'],
 'cat': '키즈',
 'emoji': '🥾',
 'image': c8['og_image'],
 'addedAt': NOWISO,
}

# 3) new-20261218-5 (G마켓 키즈, 아동 털 방한 슬리퍼 13,430 → 14,320) → new-20261221-9 헬로미니미 패딩 아기 풋워머 (오늘의집 2460820)
c9 = vc['2460820']
assert c9['status'] == 200 and c9['isSoldOut'] is False and c9['isBuyable'] is True, c9
assert c9['price'] == 21900 and c9['was'] == 40900 and c9['disc'] == 46, c9
assert c9['img_status'] == 200 and min(c9['img_size']) >= 640, c9
assert c9['isFreeDelivery'] is False and c9['soldout_word'] is False
assert c9['brand'] == '헬로미니미' and c9['name'] == '패딩 아기 풋워머 겨울 방한양말 실내발토시'
new9 = {
 'id': 'new-20261221-9',
 'name': '패딩 아기 풋워머 겨울 방한양말 실내발토시',
 'brand': '헬로미니미',
 'price': 21900,
 'was': 40900,
 'disc': 46,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['조건부 무료배송'],
 'condition': '40,900 → 21,900원(46%) · 배송비 3,000원(10만원 이상 무료배송)·제주/도서 5,000원 · ~12개월 미만·ONE SIZE·아이보리 · 평일 12:00까지 결제 시 오늘출발 · 12/24(목) 이내 도착 86% · 리뷰 13(4.6)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 40,900원 → 21,900원(46%%)'
                ' · 헬로미니미 패딩 아기 풋워머 겨울 방한양말 실내발토시(사용연령 ~12개월 미만·폴리에스터100%%·ONE SIZE·아이보리)'
                ' · 배송비 3,000원(100,000원 이상 구매 시 무료배송·제주도/도서산간 5,000원)'
                ' · 평일 12:00까지 결제 시 오늘출발(13시 이후 조회 시 내일 출발 표기)·12/24(목) 이내 도착 86%%'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.6·리뷰 13·스크랩 750'
                ' · 이미지 og:image HTTP 200·1000×1000(640px 이상)'
                ' · 교체 사유: G마켓 아동 털 방한 슬리퍼(new-20261218-5)가 13,430원 → 14,320원(77%%→75%%)으로 인상돼 내려 같은 키즈 카테고리 새 특가로 대체 등록' % STAMP),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/2460820',
 'refUrl': '',
 'note': '헬로미니미 패딩 아기 풋워머(겨울 방한양말, ~12개월 미만, ONE SIZE). 46% 할인 21,900원, 리뷰 13(4.6).',
 'ages': ['infant'],
 'cat': '키즈',
 'emoji': '🧦',
 'image': c9['og_image'],
 'addedAt': NOWISO,
}

# 4) new-20261218-6 (G마켓 키즈, 롯데백화점 폴라 방수 방한부츠 42,830 → 45,210) → new-20261221-10 아가드 아기 방한 장갑 (오늘의집 3793316)
c10 = vc['3793316']
assert c10['status'] == 200 and c10['isSoldOut'] is False and c10['isBuyable'] is True, c10
assert c10['price'] == 19900 and c10['was'] == 29900 and c10['disc'] == 33, c10
assert c10['img_status'] == 200 and min(c10['img_size']) >= 640, c10
assert c10['isFreeDelivery'] is True and c10['soldout_word'] is False
assert c10['brand'] == '아가드' and c10['name'] == '아기 방한 장갑 유아 겨울 스키 장갑'
new10 = {
 'id': 'new-20261221-10',
 'name': '아가드 아기 방한 장갑 유아 겨울 스키 장갑',
 'brand': '아가드',
 'price': 19900,
 'was': 29900,
 'disc': 33,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '29,900 → 19,900원(33%) · 무료배송 · 12개월 이상·베이지 · 평일 12:00까지 결제 시 오늘출발 · 12/23(수) 이내 도착 예정 · 리뷰 5(5.0)',
 'source': '오늘의집',
 'sourceNote': ('2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 29,900원 → 19,900원(33%%)'
                ' · 아가드 아기 방한 장갑 유아 겨울 스키 장갑(사용연령 12개월 이상·나일론/벨벳 내부·베이지·2025.10 출시)'
                ' · 무료배송 · 평일 12:00까지 결제 시 오늘출발(13시 이후 조회 시 내일 출발 표기)·12/23(수) 이내 도착 예정'
                ' · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 5·스크랩 6'
                ' · 이미지 og:image HTTP 200·1000×1000(640px 이상)'
                ' · 교체 사유: G마켓 (롯데백화점)따뜻한 아동 방수 방한부츠 폴라(new-20261218-6)가 42,830원 → 45,210원(29%%→25%%)으로 인상돼 내려 같은 키즈 카테고리 새 특가로 대체 등록' % STAMP),
 'checked': STAMP,
 'url': 'https://store.ohou.se/goods/3793316',
 'refUrl': '',
 'note': '아가드 아기 방한 장갑(유아 겨울 스키 장갑, 12개월 이상). 33% 할인 19,900원, 무료배송, 리뷰 5(5.0).',
 'ages': ['infant', 'toddler', 'kids'],
 'cat': '키즈',
 'emoji': '🧤',
 'image': c10['og_image'],
 'addedAt': NOWISO,
}

replacements = {
 'new-20261220-a3': new7,
 'new-20261218-4': new8,
 'new-20261218-5': new9,
 'new-20261218-6': new10,
}
for old_id, new in replacements.items():
    idx = [k for k, x in enumerate(d['deals']) if x['id'] == old_id]
    assert len(idx) == 1, old_id
    assert new['url'] not in [x['url'] for x in d['deals'] if x['id'] != old_id]
    assert new['name'] not in [x['name'] for x in d['deals'] if x['id'] != old_id]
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
assert sorted(r[0] for r in removed) == ['lv-20261221-2101896'], removed

new_lives = [
 {'id': 'lv-20261222-2136422', 'date': '2026-12-22', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '[12/22] 에어러브웜3 홀리데이 세일! 라이브 한정 사은품+혜택!',
  'tag': '홀리데이 세일 · 라이브 한정 사은품+혜택',
  'note': '폴레드 POLED · [1+1] 폴레드 유모차엉뜨 에어러브웜3 겨울 유모차 트라이크 방한 온열시트 열선 라이너 158,000원 → 96,300원(39%) · 무료배송 (12/21 13:04 네이버 캘린더 dc:6 키즈 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2136422',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMThfMzgg/MDAxNzk3NTU0ODkwMDE5.ifi-B1UtlzUx-qS2hOz1TA_h5oqjQICPxo197NPPNskg.exMQUUerUnMRpxluZOzTXObysp-DlFkFF2cEDjZn6Swg.PNG/image.png?type=w600_q90'},
 {'id': 'lv-20261228-2138570', 'date': '2026-12-28', 'time': '19:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] ~63% 바르맘 임산부 바디필로우 할인+추가할인🔥',
  'tag': '혜택플러스(12/28 23:59까지) · 라이브 단독 추가할인',
  'note': '바르맘 · 바르맘 임산부 바디필로우 F자 베개 임신 축하 만삭 허리통증 선물 170,000원 → 93,800원(44%) · 무료배송 · 혜택플러스(12/28 23:59까지) (12/21 13:04 네이버 캘린더 dc:6 키즈 신규 확인)',
  'url': 'https://shoppinglive.naver.com/livebridge/2138570',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMjFfMTQ2/MDAxNzk3ODIzOTY4MDgw.UDxyh8jOC2nERWbgvSSKVvtAVOhTml-JD5Vi-ZSoqlkg.CiQx7kFxQcA3_BYR10V1cPRYJ5zsHXd--Qn_YGljRjsg.JPEG/image.jpg?type=w600_q90'},
]
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

assert len(d['lives']) == 128, len(d['lives'])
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
