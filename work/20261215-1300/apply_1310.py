import json, shutil

P = 'deals.json'
shutil.copy(P, 'work/20261215-1300/deals_backup_1305.json')
d = json.load(open(P, encoding='utf-8'))
deals = {x['id']: x for x in d['deals']}

STAMP = '2026-12-15 13:10'

# id -> (재확인 근거 문구, 새 condition 또는 None)
upd = {
 # ---- 오늘의집 18 (가격 전부 유지) ----
 'new-20261209-2': ('20,160원·정가 25,000원(19%) 유지·품절 아님·15:00 결제 시 오늘 출발·내일(수) 이내', None),
 'new-20261208-6': ('18,500원·정가 25,900원(29%) 유지·품절 아님·제주/도서 3,000원·12/17(목) 90%', None),
 'new-20261208-5': ('25,900원·정가 45,900원(43%) 유지·품절 아님·무료배송·제주/도서 5,000원·지금 주문 시 내일 출발·12/17(목) 94%',
   '무료배송(제주/도서 5,000원) · 170g 60매 · 지금 주문 시 내일 출발 · 12/17(목) 이내 94%'),
 'new-20261208-1': ('59,800원·정가 82,000원(27%) 유지·품절 아님·무료배송·제주/도서 5,000원·지금 주문 시 내일 출발·12/17(목) 93%',
   '무료배송(제주/도서 5,000원) · 1BOX 4팩 · 지금 주문 시 내일 출발 · 12/17(목) 이내 도착 93%'),
 'new-20261207-1': ('53,900원·정가 69,000원(21%) 유지·품절 아님·무료배송·제주/도서 3,000원·14:00 결제 시 오늘 출발·12/17(목) 91%', None),
 'new-20261204-01': ('67,500원·정가 89,700원(24%) 유지·품절 아님·17:00 결제 시 오늘 출발·12/17(목) 90%', None),
 'new-20261203-01': ('13,500원·정가 29,900원(54%) 유지·품절 아님·무료배송·제주/도서산간 배송 불가·12/17(목) 93%', None),
 'new-20261130-11': ('28,900원·정가 42,900원(32%) 유지·품절 아님·14:00 결제 시 오늘 출발·제주/도서 5,000원·내일(수) 이내',
   '무료배송(제주/도서 5,000원) · 4팩 · 14:00 결제 시 오늘 출발 · 내일(수) 이내 도착'),
 'new-20261129-30': ('43,500원·정가 68,000원(36%) 유지·품절 아님·무료배송·제주/도서 5,000원·지금 주문 시 내일 출발·12/17(목) 95%·리뷰 1,219',
   '무료배송(제주/도서 5,000원) · 1BOX(3팩) · 지금 주문 시 내일 출발 · 12/17(목) 이내 도착 95% · 리뷰 1,219'),
 'new-20261129-29': ('11,900원·정가 19,900원(40%) 유지·품절 아님·무료배송·제주/도서 5,000원·12/17(목) 84%·리뷰 1,702', None),
 'new-20261129-19': ('24,900원·정가 49,000원(49%) 유지·품절 아님·14:00 결제 시 오늘 출발·제주/도서 4,000원·12/17(목) 95%', None),
 'new-20261129-18': ('82,000원·정가 109,000원(24%) 유지·품절 아님·무료배송·제주/도서 5,000원·지금 주문 시 내일 출발·12/17(목) 93%',
   '무료배송(제주/도서 5,000원) · 필터 21개 포함 · 지금 주문 시 내일 출발 · 12/17(목) 이내 도착 93%'),
 'ohou-new-10': ('13,230원·정가 23,900원(44%) 유지·품절 아님·무료배송·제주/도서 5,000원·지금 주문 시 내일 출발·12/17(목) 93%·리뷰 589',
   '무료배송(제주/도서 5,000원) · 지금 주문 시 내일 출발 · 12/17(목) 이내 도착 93% · 리뷰 589'),
 'ohou-new-09': ('17,000원·정가 28,000원(39%) 유지·품절 아님·배송 3,000원(7만원↑ 무료)·제주/도서산간 배송 불가·14:00 결제 시 오늘 출발·12/17(목) 88%', None),
 'ohou-new-06': ('11,800원·정가 12,800원(7%) 유지·품절 아님·도서산간 3,000원·제주 배송 불가·12/18(금) 99%', None),
 'meokkaebi-06': ('17,900원·정가 22,200원(19%) 유지·품절 아님·무료배송·제주/도서 6,000원·지금 주문 시 내일 출발·12/17(목)',
   '무료배송(제주/도서 6,000원) · 롱떡뻥 6봉 외 6종 · 지금 주문 시 내일 출발 · 12/17(목) 이내 도착'),
 'meokkaebi-05': ('19,900원·정가 43,800원(54%) 유지·품절 아님·무료배송·제주/도서 5,000원·12/18(금) 99%', None),
 'meokkaebi-03': ('17,900원·정가 25,700원(30%) 유지·품절 아님·무료배송·제주/도서 5,000원·내일(수) 이내', None),
 # ---- 무신사 5 (가격 전부 유지) ----
 'new-20261208-4': ('21,330원·정가 40,000원(47%) 유지·품절 아님·오늘 22시까지 결제 시 내일(수) 도착보장·후기 68(4.9)', None),
 'new-20261203-07': ('63,000원·정가 115,000원(45%) 유지·품절 아님·후기 4.8(6)·키즈 세트 의류 1위',
   '무료배송(무신사 회원) · 후드 셋업(네이비) · 후기 6(4.8) · 결산 빅세일 45%'),
 'new-20261201-07': ('12,900원·정가 21,000원(39%) 유지·품절 아님·후기 20(5.0)', None),
 'new-20261201-08': ('12,900원·정가 21,000원(39%) 유지·품절 아님·후기 47(4.8)', None),
 'new-20261129-25': ('120,340원·정가 239,000원(50%) 유지·품절 아님·로고 후디 롱 패딩(PK54DW313)', None),
 # ---- 29CM 3 (가격 전부 유지) ----
 'cm29-07': ('42,900원·정가 50,900원(16%) 유지·재고 있음·리뷰 15·예약배송 12/23 이내', None),
 'cm29-06': ('19,800원·정가 23,900원(17%) 유지·재고 있음·리뷰 225·예약배송 12/23 이내', None),
 'cm29-02': ('26,900원·정가 32,900원(18%) 유지·재고 있음·리뷰 20·예약배송 12/18 이내',
   '조건부 무료배송(7만원 이상) · KC인증 CB014A653-3006 · 리뷰 20 · 예약배송 12/18 이내 배송 시작'),
 # ---- G마켓 1 · 카카오톡딜 1 ----
 'new-20261214-6': ('11,130원 쿠폰가·기존가 46,300원(표기 75%) 유지·품절 아님·오늘출발(오후 2시 전)', None),
 'new-20261129-37': ('28,500원~·정가 33,000원(13%) 유지·재고 있음·무료배송·후기 4.0(28)', None),
}

missing = [i for i in upd if i not in deals]
assert not missing, missing

for i, (reason, cond) in upd.items():
    x = deals[i]
    x['checked'] = STAMP
    prev = x.get('sourceNote', '')
    x['sourceNote'] = (prev + ' · 12/15 13:10 재확인(' + reason + ')') if prev else ('12/15 13:10 확인(' + reason + ')')
    if cond:
        x['condition'] = cond

d['updatedAt'] = '2026-12-15T13:10:00+09:00'

# ---- 라이브: 오늘 이미 시작한 방송 없음(13시 기준) → 제거 0, 신규 5 ----
new_lives = [
 {
  "id": "lv-20261215-306", "date": "2026-12-15", "time": "14:00", "platform": "네이버 쇼핑라이브",
  "title": "[블루밍] 산타 할아버지도 루돌프 주려고 쟁여둔 그 귤 🍊",
  "tag": "라이브 중 구매인증(예정) · 무료배송",
  "note": "제주아꼼이네 제주 노지 감귤 타이벡 하우스 56,600→28,600원(49%)·무료배송 · 12월 15일 오후 2시 라이브 시작(방송 페이지)",
  "url": "https://shoppinglive.naver.com/livebridge/2088338",
  "image": "https://g-selected.pstatic.net/MjAyNjExMDVfMjY4/MDAxNzkzODU0NjIxMzYw.wCJs4I2kDrhasmEZqgZtOXp1POwaWW5XBrFGeITA5Mwg.ANY9Am9NHP3maHwWGW9u9X9CLSAkUSRXkNZoIfQqtokg.JPEG/image.jpg?type=w600_q90"
 },
 {
  "id": "lv-20261215-307", "date": "2026-12-15", "time": "17:00", "platform": "네이버 쇼핑라이브",
  "title": "❣️[12월 블루밍] 2026 마지막 라방! 치즈몽땅 떡볶이 특가❣️",
  "tag": "6,100원 할인, 24시까지 · 배송 3,500원",
  "note": "낭만부부 치즈 몽땅 떡볶이 밀키트 500g 2봉 19,000→15,900원(16%)·배송 3,500원 · 12월 15일 오후 5시 라이브 시작(방송 페이지)",
  "url": "https://shoppinglive.naver.com/livebridge/2084818",
  "image": "https://g-selected.pstatic.net/MjAyNjExMDNfNTEg/MDAxNzkzNjY1NDYxMzQx.DmBrrgZmpFrsgtlRKbns54YfTGr8qt2h0OLVj74WO4Ug.FsdcagMoGGvCZQtfYkpowhQnZIRrpbJugzvq83PT040g.PNG/image.png?type=w600_q90"
 },
 {
  "id": "lv-20261215-308", "date": "2026-12-15", "time": "19:00", "platform": "네이버 쇼핑라이브",
  "title": "[홀리데이+세일] 바르맘 임산부 바디필로우 1시간 타임특가🎁⏰",
  "tag": "1시간 타임특가 · 무료배송",
  "note": "바르맘 임산부 바디필로우 F자 베개 170,000→93,800원(44%)·무료배송 · 12월 15일 오후 7시 라이브 시작(방송 페이지)",
  "url": "https://shoppinglive.naver.com/livebridge/2085291",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTBfNDQg/MDAxNzk2ODk0NDE4NDEw.QLe1aBJHzt93pP4ShpKidHz1j3WTV-fvZbNpb7nEqMMg.sdNenYpyvSdT0pLHeIxE1erY5XspYz_dzhu-88NA5ZUg.JPEG/image.jpg?type=w600_q90"
 },
 {
  "id": "lv-20261215-309", "date": "2026-12-15", "time": "19:30", "platform": "네이버 쇼핑라이브",
  "title": "[블루밍데이즈] 🎄메리크리스마스🎁 트위스트앤드링크",
  "tag": "무료배송 · 아이 음료 특가",
  "note": "미식곳간 무탄산 어린이 음료 트위스트앤드링크 12병/24병 29,000→15,900원(45%)·무료배송 · 12월 15일 오후 7시 30분 라이브 시작(방송 페이지)",
  "url": "https://shoppinglive.naver.com/livebridge/2099433",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMDdfODcg/MDAxNzk2NjM3MzEzMjc3._fKFVPL3b3ooL2Nyr8PMuFQ6qK4EM9nZlNn7k2Z8KKog.fE9w8PQISoa-4qaRYYPxqLw1OhUhicSPiVKfYklPj1Mg.JPEG/image.jpg?type=w600_q90"
 },
 {
  "id": "lv-20261215-310", "date": "2026-12-15", "time": "21:00", "platform": "네이버 쇼핑라이브",
  "title": "[블루밍 앵콜전] 🏆엄빠감사제 라이브 2부🏆",
  "tag": "전 제품 최대 70% 특가 · 무료배송",
  "note": "프랭클린 아기 세탁세제 무향 리필 1L 80,000→12,900원(83%)·무료배송 · 12월 15일 오후 9시 라이브 시작(방송 페이지)",
  "url": "https://shoppinglive.naver.com/livebridge/2121762",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMDRfNSAg/MDAxNzk2MzY5Nzk1ODcz.f8tPLHHnAr43x7qX35_zBdsiZBfsxpywTp-9DLC4EyYg.uqvd3FBVa7F9riHJzvaBr_IWAPXXoFaaIbKJ_u1JZekg.JPEG/image.jpg?type=w600_q90"
 },
]

have = {x['id'] for x in d['lives']}
titles = {(x['date'], x['time'], x['title']) for x in d['lives']}
added = []
for lv in new_lives:
    if lv['id'] in have or any(lv['date'] == dt and lv['time'] == t and lv['title'][:8] in et for dt, t, et in titles):
        continue
    have.add(lv['id'])
    titles.add((lv['date'], lv['time'], lv['title']))
    added.append(lv)

# 13:10 기준 이미 시작한 방송 제거(오늘 13:00 이전 시작)
now = ('2026-12-15', '13:10')
removed = [x for x in d['lives'] if (x['date'], x['time']) < now]
d['lives'] = [x for x in d['lives'] if (x['date'], x['time']) >= now] + added
d['lives'].sort(key=lambda x: (x['date'], x['time']))

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deals', len(d['deals']), 'lives', len(d['lives']), 'added', len(added), 'removed', len(removed))
print('removed names', [x['title'][:30] for x in removed])
