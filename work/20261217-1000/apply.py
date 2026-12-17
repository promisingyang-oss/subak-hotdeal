#!/usr/bin/env python3
# 2026-12-17 10:00 회차 반영 스크립트
import json, shutil, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(BASE, 'deals.json')
CHECKED = '2026-12-17 10:12'
UPDATED = '2026-12-17T10:38:00+09:00'

with open(SRC, encoding='utf-8') as f:
    d = json.load(f)

# ---------- 1) deals ----------
by_id = {x['id']: x for x in d['deals']}
targets = [x for x in d['deals'] if x.get('checked') == '2026-12-17 08:13']
assert len(targets) == 34, len(targets)

# 개별 재확인 문구 (sourceNote 끝에 붙일 내용)
notes = {
 'new-20261210-1': '무신사 28,320원·정가 59,000원(52%) 유지·후기 4.3(4)·판매중',
 'new-20261207-03': '무신사 8,030원·정가 29,900원(73%) 유지·후기 5(5.0)·판매중',
 'new-20261215-1': '무신사 19,470원·정가 99,900원(81%) 유지·후기 5(10)·판매중',
 'new-20261205-01': '오늘의집 8,900원·정가 28,800원(69%) 유지·무료배송·12/21(월) 이내 90%',
 'new-20261214-2': '오늘의집 14,500원·정가 41,000원(64%) 유지·배송 3,000원(3만↑ 무료)·12/21(월) 97%',
 'new-20261205-03': '오늘의집 11,490원·정가 29,900원(61%) 유지·무료배송·지금 주문 시 내일 출발·12/21(월) 96%',
 'new-20261204-02': '오늘의집 10,900원·정가 15,000원(27%) 유지·무료배송·내일(금) 이내 도착',
 'new-20261203-05': '무신사 34,320원·정가 79,000원(57%) 유지·후기 5(6)·판매중',
 'new-20261201-20': 'G마켓 12,320원·기존가 17,600원(30%) 유지·배송 3,000원(3만↑ 무료)·내일 12/18(금) 출발',
 'new-20261201-19': 'G마켓 쿠폰가 24,510원·기존가 25,800원(5%) 유지·무료배송(CJ)',
 'new-20261201-10': '오늘의집 23,900원·정가 45,000원(46%) 유지·무료배송·내일(금) 이내 도착',
 'new-20261201-09': '오늘의집 16,490원·정가 32,900원(49%) 유지·무료배송·내일(금) 이내 도착',
 'new-20261130-12': '오늘의집 47,900원·정가 76,000원(36%) 유지·무료배송·12:00까지 결제 시 오늘 출발',
 'new-20261129-32': 'G마켓 쿠폰가 11,610원·기존가 14,500원(19%) 유지·오늘출발(11시 전)·12/18(금) 97%',
 'new-20261129-20': '오늘의집 21,900원·정가 27,900원(21%) 유지·무료배송·12/21(월) 82%',
 'new-20261129-12': 'G마켓 11,290원·기존가 14,100원(19%) 유지·12/21(월) 출발·12/22(화) 80%',
 'new-20261129-06': '오늘의집 5,200원·정가 6,500원(20%) 유지·배송 3,000원(3만↑ 무료)·12/21(월) 99%',
 'new-20261129-05': '오늘의집 108,900원·정가 125,000원(12%) 유지·무료배송·내일(금) 이내 도착',
 'new-20261129-02': '오늘의집 41,800원·정가 79,800원(47%) 유지·무료배송·12/21(월) 87%',
 'ohou-new-13': '오늘의집 13,000원·정가 16,200원(19%) 유지·무료배송·12/23(수) 92%',
 'ohou-new-12': '오늘의집 11,900원·정가 16,500원(27%) 유지·배송 3,500원 선결제·12/21(월) 99%',
 'ohou-new-07': '오늘의집 33,900원·정가 79,200원(57%) 유지·무료배송·12/21(월) 94%',
 'ohou-new-04': '오늘의집 36,700원·정가 77,960원(52%) 유지·무료배송·12/21(월) 92%',
 'ohou-new-03': '오늘의집 24,900원·정가 37,800원(34%) 유지·무료배송·12/21(월) 80%',
 'new-20261214-3': '오늘의집 14,900원·정가 25,800원(42%) 유지·배송 3,000원(4만↑ 무료)·12/18(금) 99%',
 'ohou-new-01': '오늘의집 123,440원·정가 174,000원(29%) 유지·무료배송·12/21(월) 87%',
 'gmarket-new-01': 'G마켓 16,630원·기존가 28,180원(40%) 유지·배송 3,000원(10만↑ 무료)·12/18(금) 81%',
 'new-20261214-4': '오늘의집 26,900원·정가 33,900원(20%) 유지·무료배송·12/21(월) 99%',
 'meokkaebi-02': '오늘의집 19,390원·정가 27,900원(30%) 유지·무료배송·12/22(화) 91%',
 'meokkaebi-01': '오늘의집 25,900원·정가 41,160원(37%) 유지·무료배송·12/21(월) 94%',
 'new-20261214-5': 'G마켓 쿠폰가 9,890원·기존가 11,900원(16%) 유지·무료배송·12/22(화) 출발·12/23(수) 87%',
 'new-20261216-1': '오늘의집 12,360원·정가 28,720원(56%) 유지·무료배송·12/21(월) 89%',
 'new-20261216-2': '오늘의집 34,900원·정가 50,900원(31%) 유지·무료배송·12/21(월) 이내 도착',
}

for x in targets:
    if x['id'] == 'new-20261201-14':
        continue
    assert x['id'] in notes, x['id']
    x['sourceNote'] = x['sourceNote'] + f" · 12/17 10:12 재확인({notes[x['id']]}) → 유지"
    x['checked'] = CHECKED

# 조건 문구 정정(실측값 반영)
by_id['new-20261205-03']['condition'] = '무료배송 · 500g × 4팩(2kg) · 제주/도서산간 배송 불가 · 지금 주문 시 내일 출발 · 12/21(월) 이내 96%'
by_id['gmarket-new-01']['condition'] = '16,630원(40%) · 배송비 3,000원(100,000원 이상 무료, 제주 3,000/도서 5,000원) · 오늘출발(오후 12시 전) · 12/18(금)까지 81%'

# 가격 인상 1건 교체: 네이쳐러브메레 흡착식판(19,350→19,880원) → 소베맘 흡착식판
old = by_id['new-20261201-14']
new = {
  "id": "new-20261217-2",
  "name": "소베맘 아이플레이트 자기주도 이유식 냠냠 흡착식판",
  "brand": "소베맘",
  "price": 19900,
  "was": 43900,
  "disc": 54,
  "unitLabel": "",
  "unitValue": None,
  "unitBase": None,
  "unitWord": "",
  "badges": [],
  "condition": "배송 3,000원 선결제(제주/도서 5,000원) · 자기주도 이유식 흡착식판 · 12/22(화) 이내 도착 예정 · 리뷰 1(5.0)",
  "source": "오늘의집",
  "sourceNote": "19,900원(정가 43,900원·54%) · 배송 3,000원 선결제·제주/도서산간 5,000원 · 2026-12-17 10:08 오늘의집 상품 페이지 확인(판매중·품절 아님) · 교체사유: 직전 네이쳐러브메레 자동차/ABC비행기 흡착식판 모음전 쿠폰가가 19,350원 → 19,880원(26%→24%)으로 인상",
  "checked": "2026-12-17 10:08",
  "url": "https://store.ohou.se/goods/3203455",
  "refUrl": "",
  "note": "분리형 디바이더 실리콘 흡착식판. 43,900원 → 19,900원(54%), 배송 3,000원 선결제·제주/도서 5,000원.",
  "ages": ["infant", "toddler"],
  "cat": "유아용품",
  "emoji": "🍽️",
  "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-309895789248512.png?w=1200",
  "addedAt": "2026-12-17T10:08:00+09:00"
}
idx = d['deals'].index(old)
d['deals'][idx] = new

# ---------- 2) lives ----------
now = '2026-12-17 10:32'
def started(x):
    return x['date'] == '2026-12-17' and x['time'] <= now[11:]

before = len(d['lives'])
removed = [x['id'] for x in d['lives'] if started(x)]
d['lives'] = [x for x in d['lives'] if not started(x)]

newlive = {
  "id": "lv-20261222-2131198",
  "date": "2026-12-22",
  "time": "10:00",
  "platform": "네이버 쇼핑라이브",
  "title": "[블루밍데이즈] 앵콜! 몽글이 세척솔 35% · 젖병 체험팩 9,500원",
  "tag": "세척솔 35% 할인 · 젖병 체험팩 9,500원",
  "note": "하이비 몽글이 젖병세척솔 세트 18,000원 → 13,900원 · 배송 3,000원 · 하이비몰 (12/17 10:30 네이버 캘린더 12/22 키즈 탭 확인)",
  "url": "https://shoppinglive.naver.com/livebridge/2131198",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTRfMjQ1/MDAxNzk3MjMyMzY0NDIy.KWLQGLR-KGsTgDEsO5U512VG9As0pj1QlxcZ2YLx91Ug.wonqqpBWO1SLOIudN-dAtYHVRuM61MZK0YUBOPqPP7cg.JPEG/image.jpg?type=f320_480_q90"
}
assert not any(x['id'] == newlive['id'] for x in d['lives'])
d['lives'].append(newlive)
# 날짜·시간 순 정렬 유지
def key(x):
    return (x['date'], x['time'], x['platform'])
d['lives'] = sorted(d['lives'], key=key)

d['updatedAt'] = UPDATED

# ---------- 3) 검증 ----------
ids = [x['id'] for x in d['deals']]
assert len(ids) == len(set(ids)), 'deal id dup'
lids = [x['id'] for x in d['lives']]
assert len(lids) == len(set(lids)), 'live id dup'
assert len(d['deals']) >= 100
future = [x['id'] for x in d['deals'] if x['checked'] > '2026-12-17 10:38']
assert not future, future
# 주말/공구 보존 확인
print(json.dumps({
  'deals': len(d['deals']), 'lives_before': before, 'lives_after': len(d['lives']),
  'removed_lives': removed, 'weekend': len(d['weekend']), 'gonggu': len(d['gonggu']),
  'weekendUpdatedAt': d['weekendUpdatedAt'], 'gongguUpdatedAt': d['gongguUpdatedAt'],
  'gongguLinkCheckedAt': d['gongguLinkCheckedAt'], 'updatedAt': d['updatedAt']}, ensure_ascii=False, indent=1))

with open(SRC, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', SRC)
