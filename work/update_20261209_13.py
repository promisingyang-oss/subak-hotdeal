import json, datetime, io, collections

P = 'deals.json'
d = json.load(open(P, encoding='utf-8'))

# id -> (checked time, new condition (or None to keep), sourceNote append text)
U = {
 'new-20261130-18': ('2026-12-09 13:05', '로켓프레시 · 1kg · 내일(목) 도착 · 상품평 60,144',
    '쿠팡 검색결과: 10,900원·27% → 7,850원(100g당 785원)·내일(목) 새벽 도착·5(60,144) → 유지'),
 'new-20261129-20': ('2026-12-09 13:06', '무료배송 · 제주 배송 불가 · 12/11(금) 이내 도착 88%',
    '오늘의집: 27,900원·21% → 21,900원·무료배송·12/11(금) 이내 88% → 유지'),
 'new-20261129-19': ('2026-12-09 13:06', '무료배송 · KC 인증 R-R-HU1-HWN-100 · 특가 · 12/11(금) 이내 도착 93%',
    '오늘의집: 49,000원·49% → 24,900원·무료배송·12/11(금) 이내 93% → 유지'),
 'new-20261129-18': ('2026-12-09 13:07', '무료배송 · 필터 21개 포함 · 14:00 결제 시 오늘 출발 · 12/11(금) 이내 도착 93%',
    '오늘의집: 109,000원·24% → 82,000원·무료배송·12/11(금) 이내 93% → 유지'),
 'new-20261129-06': ('2026-12-09 13:07', '배송비 3,000원 · 30,000원 이상 구매 시 무료 · 12/11(금) 이내 도착 99%',
    '오늘의집: 6,500원·20% → 5,200원·배송 3,000원(3만↑ 무료)·12/11(금) 이내 99% → 유지'),
 'new-20261129-05': ('2026-12-09 13:07', '무료배송 · 800g 3캔 · 12/11(금) 이내 도착',
    '오늘의집: 125,000원·12% → 108,900원·무료배송·12/11(금) 이내 → 유지'),
 'ohou-new-13': ('2026-12-09 13:08', '무료배송 · 900g 2개 · 12/15(화) 이내 도착 92%',
    '오늘의집: 16,200원·19% → 13,000원·무료배송·12/15(화) 이내 92% → 유지'),
 'ohou-new-12': ('2026-12-09 13:08', '배송 3,500원 선결제 · 주문제작 · 12/11(금) 이내 도착 99%',
    '오늘의집: 16,500원·27% → 11,900원·배송 3,500원·12/11(금) 이내 99% → 유지'),
 'ohou-new-10': ('2026-12-09 13:08', '무료배송 · 12/11(금) 이내 도착 93% · 리뷰 587',
    '오늘의집: 23,900원·44% → 13,230원·무료배송·12/11(금) 이내 93% → 유지'),
 'ohou-new-09': ('2026-12-09 13:08', '배송비 3,000원 · 70,000원 이상 구매 시 무료 · 12/11(금) 이내 도착 88%',
    '오늘의집: 28,000원·39% → 17,000원·배송 3,000원(7만↑ 무료)·12/11(금) 이내 88% → 유지'),
 'ohou-new-07': ('2026-12-09 13:08', '특가 · 무료배송 · 190ml 48팩 · 12/11(금) 이내 도착 94%',
    '오늘의집: 79,200원·57% → 33,900원·무료배송·12/11(금) 이내 94% → 유지'),
 'ohou-new-06': ('2026-12-09 13:08', '무료배송 · 450g 2개 · 제주 배송 불가 · 12/14(월) 이내 도착 99%',
    '오늘의집: 12,800원·7% → 11,800원·무료배송·12/14(월) 이내 99% → 유지'),
 'new-20261208-4': ('2026-12-09 13:09', '무료배송 · 캐슈넛 털안감 부츠 · 후기 67(4.9) · 오늘 22시까지 결제 시 내일(목) 도착보장',
    '무신사: 40,000원·47% → 21,330원·후기 4.9(67)·오늘 22시까지 결제 시 내일(목) 도착보장 → 유지'),
 'new-20261129-25': ('2026-12-09 13:09', '무료배송 · 로고 후디 롱 패딩(PK54DW313)',
    '무신사: 239,000원·49% → 121,470원·최저가 도전 → 유지'),
 'new-20261203-05': ('2026-12-09 13:09', '무료배송 · 히커리(K2733002SD-K) · 후기 4',
    '무신사: 79,000원·55% → 35,700원·후기 5(4) → 유지'),
 'new-20261208-1': ('2026-12-09 13:10', '무료배송 · 1BOX 4팩 · 12/11(금) 이내 도착 93%',
    '오늘의집: 82,000원·27% → 59,800원·무료배송·12/11(금) 이내 93% → 유지'),
 'new-20261204-01': ('2026-12-09 13:10', '무료배송 · 정가 89,700원 · 800g × 3캔 · 17:00 까지 결제 시 오늘 출발 · 12/11(금) 이내 도착 90%',
    '오늘의집: 89,700원·24% → 67,500원·무료배송·12/11(금) 이내 90% → 유지'),
 'ohou-new-05': ('2026-12-09 13:10', '무료배송 · 3팩 1BOX · 12/11(금) 이내 94%',
    '오늘의집: 98,000원·35% → 63,000원·무료배송·리뷰 1,693·12/11(금) 이내 94% → 유지'),
 'ohou-new-04': ('2026-12-09 13:10', '무료배송 · 70매 20팩 · 리뷰 20,182 · 12/11(금) 이내 92%',
    '오늘의집: 77,960원·52% → 36,700원·무료배송·리뷰 20,182·12/11(금) 이내 92% → 유지'),
 'new-20261209-2': ('2026-12-09 13:10', '무료배송 · 롱떡뻥 6개세트 · 내일(목) 이내 도착',
    '오늘의집: 25,000원·19% → 20,160원·무료배송·내일(목) 이내 → 유지'),
 'new-20261129-12': ('2026-12-09 13:10', '무료배송 · 5kg · 12/14(월) 출발 예정 · 12/16(수)까지 98%',
    'G마켓: 기존가 15,600원·16% → 12,950원·무료배송 CJ·12/14(월) 출발·12/16(수)까지 98% → 유지'),
 'cm29-07': ('2026-12-09 13:11', '조건부 무료배송(7만원 이상) · 신상품 · 리뷰 7',
    '29CM: 50,900원·16% → 42,900원·배송 3,000원(7만↑ 무료)·리뷰 7 → 유지'),
 'cm29-06': ('2026-12-09 13:11', '조건부 무료배송(7만원 이상) · 리뷰 208',
    '29CM: 23,900원·17% → 19,800원·배송 3,000원(7만↑ 무료)·리뷰 208 → 유지'),
 'cm29-02': ('2026-12-09 13:11', '조건부 무료배송(7만원 이상) · KC인증 · 리뷰 13',
    '29CM: 32,900원·18% → 26,900원·배송 3,000원(7만↑ 무료)·리뷰 13 → 유지'),
 'meokkaebi-06': ('2026-12-09 13:11', '무료배송 · 롱떡뻥 6봉 외 6종 · 12/11(금) 이내 도착',
    '오늘의집: 22,200원·19% → 17,900원·무료배송·12/11(금) 이내 → 유지'),
}

by = {x['id']: x for x in d['deals']}
missing = [i for i in U if i not in by]
assert not missing, missing
for i, (chk, cond, add) in U.items():
    x = by[i]
    x['checked'] = chk
    if cond:
        x['condition'] = cond
    sn = x.get('sourceNote', '')
    x['sourceNote'] = sn + ' · ' + add

# ---- lives ----
before = len(d['lives'])
d['lives'] = [x for x in d['lives'] if x['id'] != 'lv-20261209-98']
removed = before - len(d['lives'])

new_lives = [
 {'id': 'lv-20261209-114', 'date': '2026-12-09', 'time': '14:00', 'platform': '네이버 쇼핑라이브',
  'title': '[셀렉더요그] 꾸덕한 수제 그릭 요거트 특가',
  'tag': '한국중소벤처기업유통원 지원 라이브',
  'note': '셀렉더요그 수제 그릭요거트 플레인 무가당 오리지널 500g 13,000원 → 12,000원(7%) · 배송비 3,500원',
  'url': 'https://shoppinglive.naver.com/livebridge/2120321',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDdfNDIg/MDAxNzk2NjE5NzA3NDE4.Mgkoe5BRzxUeYPN9GeX6iZW9HUlkp_Nq8zbAtWDNsasg.4OH6y42uvOuMqqOMffZymj_eRE2yRFmhqTtxxxvtnrkg.PNG/image.png?type=w600_q90'},
 {'id': 'lv-20261209-115', 'date': '2026-12-09', 'time': '14:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍앵콜] 오뚜기 브랜드데이 단하루 특가 LIVE💖',
  'tag': '구매왕 이벤트',
  'note': '오뚜기밥 18개 2가지맛 선택 총36개 1BOX 56,880원 → 34,900원(38%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2110454',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMjRfNzgg/MDAxNzk1NDk1MDY2Mjcy.v3CBgwR_lMWo3tjgcMpXlpptBxQNsHErmTwgSAj7QJYg.G0v_Ja2ptYp36bDH2YBYzbDFfi2CozfWm-ru8wNZ4hAg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261215-114', 'date': '2026-12-15', 'time': '10:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] 동원 겨울간식 특가 라이브 & 쿠폰팩데이 추가할인혜택',
  'tag': '구매인증 이벤트(10명)',
  'note': '동원 케바삭 후라이드 치킨 250g 5개(고추마요 순살) 39,900원 → 22,400원(43%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2086951',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDhfMjM0/MDAxNzk2NzE4MDUxMDU2.ShNLbZUeyJIROYEzl7LePoHn2vZEbWeF0u3QjBp4fNwg.N3WXkWufr33dAy4OjSfqB_4X3hOdd2w-gYclTKGsQoEg.PNG/image.png?type=w600_q90'},
 {'id': 'lv-20261215-115', 'date': '2026-12-15', 'time': '10:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] 우고래빗 12월 홀리데이+세일 ~61% 💝특별 사은품💝',
  'tag': '우고래빗X홀리데이 최대 61% 할인',
  'note': '우고래빗 하루견과 올웨이즈 선물세트 60봉 69,900원 → 48,900원(30%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2109573',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDRfMTU5/MDAxNzk2MzYzNDk0NDY3.4K5SziM0moJgKefWxnhQgRz3ZafaZsfBgqC3rKpmKOYg.Ay5ZQSJ46-dUJCdXnH0L8dgqwthXr78Os60W_PVsrj0g.PNG/image.png?type=w600_q90'},
]
ids = {x['id'] for x in d['lives']}
for nl in new_lives:
    assert nl['id'] not in ids, nl['id']
    d['lives'].append(nl)

d['lives'].sort(key=lambda x: (x.get('date', ''), x.get('time', ''), x['id']))

# updatedAt = actual time now (KST)
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d['updatedAt'] = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deals', len(d['deals']), 'lives', len(d['lives']), 'removed', removed, 'added', len(new_lives), 'updatedAt', d['updatedAt'])
c = collections.Counter(x['id'] for x in d['deals'])
print('dup deals', [k for k, v in c.items() if v > 1])
c2 = collections.Counter(x['id'] for x in d['lives'])
print('dup lives', [k for k, v in c2.items() if v > 1])
print('unchecked older than 08:15:', sum(1 for x in d['deals'] if x.get('checked', '') < '2026-12-09 08:16'))
