# -*- coding: utf-8 -*-
import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261222-0000'
PATH = '/workspace/subak-hotdeal/deals.json'
KST = datetime.timezone(datetime.timedelta(hours=9))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0000_1222.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
STAMP_SHORT = STAMP[11:]
print('apply start', now.strftime('%Y-%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-22' and now.hour == 0, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 27 and len(set(targets)) == 27
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 27, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 27}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 20:04' for x in sel)

# ---- 72시간 규칙: 처리 시각 기준 판정 ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [(x['id'], x['cat'], round((now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() / 3600, 2)) for x in expired])
for o in sorted(d['deals'], key=lambda x: x['addedAt'])[:4]:
    print('  next', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')
if expired:
    raise SystemExit('EXPIRED_ITEMS_NEED_REPLACEMENT: %s' % [(x['id'], x['cat']) for x in expired])

# ---- 오늘의집 27건: 유지 ----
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
    x['sourceNote'] += (' · 12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                        % (STAMP_SHORT, format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['checked'] = STAMP
    kept += 1
assert kept == 27, kept
print('ohou kept', kept)

# ---- 라이브: 지난 방송 제거 & 12/29 신규 8건 보충 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed))
for r in sorted(removed, key=lambda r: (r[1], r[2], r[0])):
    print('  ', r)
assert removed == [], removed

nv_suffix = ' · 12/22 %s 네이버 캘린더(dc:6 키즈·dc:2 푸드) 확인' % STAMP_SHORT
kk_suffix = ' (12/22 %s 카카오 캘린더 12/29 식품 탭 신규 오픈 확인)' % STAMP_SHORT
new_lives = [
    {
        "id": "lv-20261229-62818",
        "date": "2026-12-29",
        "time": "10:00",
        "platform": "카카오 쇼핑라이브",
        "title": "그릭데이 베스트 최대 36% 할인!",
        "tag": "인기상품 할인 + 증정",
        "note": "그릭데이 · 그릭데이 그릭요거트 100g 8종 맛보기 세트 34,000원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/62818",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261208152813_a1726f0ef06248a58be1c5a1dd15ea00.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261229-2136855",
        "date": "2026-12-29",
        "time": "10:30",
        "platform": "네이버 쇼핑라이브",
        "title": "🎄연말 밥도둑 유토피아 간장게장 1+1 🦀",
        "tag": "라이브에서만 특별 할인🎁",
        "note": "유토피아간장게장 · [1+1] 유토피아 간장게장🦀감태김 증정 · 유토피아 프리미엄 금게 간장게장 2.6kg 132,000원 → 73,800원(44%)" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2136855",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMThfOTQg/MDAxNzk3NTY4MzI5MzA4.fkr_EHRGNIACWZm0130LeF6nPuz8T3cCUH_Gs-udNBEg.KufGFpb_qURGDXEfM5qXwF6bjTaCxd0rgSLwRoqqPE0g.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261229-2131498",
        "date": "2026-12-29",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "삼다수X광동! 광동이 전하는 제주삼다수 AI 라이브",
        "tag": "광동X삼다수 특별 혜택",
        "note": "광동제약 직영스토어 · [광동 직영] 제주 삼다수 무라벨 2L 6개 + 500ml 20개 (유.무라벨 랜덤 발송) 17,460원 → 17,080원(2%) · 상품 32종" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2131498",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTZfMTA3/MDAxNzk3MzgwNzIzMzY5.Yb_zmjM6fFN8Jq77yruIyQXoSbc6WbfhqdaA8QASDDQg.O97HhNs4EaEw3CMq4o9h7TIXWsgt8DSAnWoNZnGxJskg.PNG/live_up1.png?type=w600_q90",
    },
    {
        "id": "lv-20261229-62719",
        "date": "2026-12-29",
        "time": "11:30",
        "platform": "카카오 쇼핑라이브",
        "title": "농협안심한우 1++ 연말특가 구이불고기선물세트 총출동",
        "tag": "구매인증 전원 기프티콘 증정",
        "note": "농협안심한우 · 농협안심한우 1++등급 불고기&국거리 2kg (기타 옵션 상세설명 참조) 89,000원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/62719",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261204133357_c5f65fd87a484c8d96b8938a2a5ecf60.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261229-62867",
        "date": "2026-12-29",
        "time": "17:00",
        "platform": "카카오 쇼핑라이브",
        "title": "[뭇나x대정한우] 새해맞이 간편식 특가 찬스!",
        "tag": "추가할인 쿠폰&구매인증 혜택",
        "note": "대정한우 뭇나 · 한우 사태살 듬뿍 뼈없는 갈비탕 600g, 투뿔한우 고기곰탕&갈비탕 외 한돈고추장/간장불고기·언양불고기·LA꽃갈비 9,900원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/62867",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209133628_cbf30f1f272f40798620cb6a696e682b.png?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261229-63208",
        "date": "2026-12-29",
        "time": "17:00",
        "platform": "카카오 쇼핑라이브",
        "title": "국내산 무항생제 1등급 오리로스 외 2종 모음",
        "tag": "선착순쿠폰 + 연휴 전 도착",
        "note": "집에서 먹자 · 국내산 1등급 무항생제 냉장 오리고기 500g 오리로스 오리불고기 3종 25,900원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/63208",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261221112622_4da69d7b298a41ec8893516b8193fa91.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261229-2103303",
        "date": "2026-12-29",
        "time": "20:30",
        "platform": "네이버 쇼핑라이브",
        "title": "비비고 문질러도 안심되는,유아 아기 매트 리포소",
        "tag": "라이브 전용 추가할인 쿠폰 발급",
        "note": "리포소 홈 · 리포소홈 층간소음 안심 폴더매트 빅매트 아기 유아 거실 놀이방 200x240 크림아이보리 387,000원 → 209,000원(45%) · 국내 생산, 안심 매트(상품 19종)" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2103303",
        "image": "https://g-selected.pstatic.net/MjAyNjA3MjJfMTgx/MDAxNzg0NzAzMDg1ODI2.nOhfk1tXgIod0kpj1huEzp3OKIcv--at-izpkuG-l_kg.RgtoUvQIrI5gsL-HNKDa0utar7Gw-MOTFhmh0LL6nzAg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261229-63090",
        "date": "2026-12-29",
        "time": "20:30",
        "platform": "카카오 쇼핑라이브",
        "title": "켈로그 크리스마스 특별 굿즈 시리얼/프링글스/에너지바외",
        "tag": "카카오 단독 기획&사은품",
        "note": "켈로그 공식 판매처 · 토니 기모 담요+켈로그 시리얼 2팩 단독 구성 세트 20,800원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/63090",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261218152309_35746fa857ba42c182eb0cbb65672580.jpg?type=thumb&opt=R1080x1080",
    },
]
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
# 기존 순서 보존: 안정 정렬 (기존 항목 상대순서 유지, 신규는 해당 시각 묶음 끝에 붙음)
d['lives'] = sorted(d['lives'], key=lambda l: (l['date'], l['time']))

assert len(d['lives']) == 127, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past
assert all('2026-12-22' <= l['date'] <= '2026-12-29' for l in d['lives'])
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
