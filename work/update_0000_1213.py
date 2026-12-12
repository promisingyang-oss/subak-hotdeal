import json, shutil, collections

P = 'deals.json'
shutil.copy(P, 'work/deals.before.1213_0000.json')
d = json.load(open(P))

NOW = '2026-12-13 00:16'
UPDATED = '2026-12-13T00:16:00+09:00'

notes = {
 'new-20261208-1': '오늘의집: 59,800원·27%(82,000원)·무료배송(제주/도서 5,000원)·리뷰 455·12/14(월) 출발·12/16(수) 93% → 유지',
 'new-20261204-01': '오늘의집: 67,500원·24%(89,700원)·무료배송·12/14(월) 출발·12/16(수) 90% → 유지',
 'new-20261203-07': '무신사 goods-detail API: finalPrice 63,000원·45%(115,000원)·후기 6(4.83) → 유지',
 'new-20261202-08': '29CM: 20,930원·58%(49,800원)·배송 3,000원(6만↑ 무료)·리뷰 1 → 유지',
 'new-20261201-07': '무신사 goods-detail API: finalPrice 12,900원·39%(21,000원)·후기 20(5.0) → 유지',
 'new-20261201-08': '무신사 goods-detail API: finalPrice 12,900원·39%(21,000원)·후기 47(4.83) → 유지',
 'new-20261129-37': '카카오톡딜: 28,500원~(13%, 33,000원)·무료배송·리뷰 28·누적구매 819 → 유지',
 'new-20261129-32': 'G마켓: 12,760원 쿠폰가(14,500원·12%)·무료배송(CJ)·12/14(월) 출발·12/15(화) 96% → 유지',
 'new-20261129-30': '오늘의집: 43,500원·36%(68,000원)·무료배송(제주/도서 5,000원)·리뷰 1,211·12/16(수) 95% → 유지',
 'new-20261129-29': '오늘의집: 11,900원·40%(19,900원)·무료배송·리뷰 1,697·12/16(수) 83% → 유지',
 'new-20261129-25': '무신사 goods-detail API: finalPrice 120,340원·50%(239,000원)·12/17(목) 도착 예정 99% → 유지',
 'new-20261129-19': '오늘의집: 24,900원·49%(49,000원)·무료배송(제주/도서 4,000원)·12/16(수) 95% → 유지',
 'new-20261129-18': '오늘의집: 82,000원·24%(109,000원)·무료배송·리뷰 5,116·12/16(수) 93% → 유지',
 'new-20261129-12': 'G마켓: 12,920원·15%(15,200원)·무료배송(CJ)·12/17(목) 출발·12/18(금) 80% → 유지',
 'new-20261201-20': 'G마켓: 14,080원·20%(17,600원)·배송 3,000원(3만↑ 무료)·12/15(화) 출발 → 유지',
 'ohou-new-10': '오늘의집: 13,230원·44%(23,900원)·무료배송·리뷰 588·12/16(수) 93% → 유지',
 'ohou-new-09': '오늘의집: 17,000원·39%(28,000원)·배송 3,000원(7만↑ 무료)·12/16(수) 88% → 유지',
 'new-20261201-14': 'G마켓: 21,200원 쿠폰가(26,500원·20%)·무료배송(한진)·12/14(월) 출발 → 유지',
 'ohou-new-07': '오늘의집: 33,900원·57%(79,200원)·무료배송(제주/도서 5,000원)·12/16(수) 94% → 유지',
 'ohou-new-06': '오늘의집: 11,800원·7%(12,800원)·12/17(목) 99% → 유지',
 'ohou-new-05': '오늘의집: 63,000원·35%(98,000원)·무료배송·리뷰 1,735로 4건 증가·12/16(수) 94% → 가격 유지',
 'ohou-new-04': '오늘의집: 36,700원·52%(77,960원)·무료배송·리뷰 20,282로 3건 증가·12/16(수) 92% → 가격 유지',
 'ohou-new-03': '오늘의집: 24,900원·34%(37,800원)·무료배송·12/16(수) 80% → 유지',
 'ohou-new-02': '오늘의집: 16,900원·50%(34,000원)·무료배송(제주/도서 3,000원)·리뷰 56·12/17(목) 99% → 유지',
 'ohou-new-01': '오늘의집: 123,440원·29%(174,000원)·무료배송(제주/도서 3,000원)·12/16(수) 87% → 유지',
 'new-20261208-4': '무신사 goods-detail API: finalPrice 21,330원·47%(40,000원)·후기 67(4.9)·12/14(월) 도착보장(22시 마감) → 유지',
 'gmarket-new-01': 'G마켓: 16,630원·40%(28,180원)·배송 3,000원(10만↑ 무료)·12/14(월) 출발 → 유지',
 'new-20261209-2': '오늘의집: 20,160원·19%(25,000원)·무료배송·12/15(화) 도착 → 유지',
 'cm29-10': '29CM: 23,800원(할인 표기 없음)·배송 2,500원(3만↑ 무료) → 유지',
 'cm29-07': '29CM: 42,900원·16%(50,900원)·7만↑ 무료배송·리뷰 11 → 유지',
 'cm29-06': '29CM: 19,800원·17%(23,900원)·리뷰 218로 1건 증가 → 가격 유지',
 'cm29-02': '29CM: 26,900원·18%(32,900원)·리뷰 17 → 유지',
 'meokkaebi-06': '오늘의집: 17,900원·19%(22,200원)·무료배송·12/15(화) 도착 → 유지',
 'meokkaebi-05': '오늘의집: 19,900원·54%(43,800원)·무료배송·12/17(목) 99% → 유지',
 'meokkaebi-03': '오늘의집: 17,900원·30%(25,700원)·무료배송·12/15(화) 도착 → 유지',
 'meokkaebi-02': '오늘의집: 19,390원·30%(27,900원)·리뷰 322·12/17(목) 92% → 유지',
}

cond_fix = {
 'ohou-new-04': ('리뷰 20,279', '리뷰 20,282'),
 'cm29-06': ('리뷰 217', '리뷰 218'),
 'ohou-new-05': ('12/16(수) 이내 94%', '12/16(수) 이내 94% · 리뷰 1,735'),
}

done = []
for x in d['deals']:
    if x['checked'] == '2026-12-12 22:08':
        x['checked'] = NOW
        x['sourceNote'] = x['sourceNote'] + ' · ' + NOW + ' 재확인(' + notes[x['id']] + ')'
        done.append(x['id'])
for k, (a, b) in cond_fix.items():
    for x in d['deals']:
        if x['id'] == k:
            if a in x['condition']:
                x['condition'] = x['condition'].replace(a, b)

new_lives = [
 {"id": "lv-20261213-216", "date": "2026-12-13", "time": "20:30", "platform": "카카오 쇼핑라이브",
  "title": "블루나물티슈 BIG SALE [7%+연말 선물 추첨]",
  "tag": "기능성물티슈+커피 증정 이벤트 · 7% 할인",
  "note": "블루나 도리도리 물티슈 · 더퍼스트 블루 70평량 70매 10팩 톡딜가 10,800원~(팩당 995원) 외 연말 특가",
  "url": "https://shoppinglive.kakao.com/live/62216",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261211153243_1a6c47cb3d2d4a789cf0026cbd039b05.jpg?type=thumb&opt=R1080x1080"},
 {"id": "lv-20261218-11", "date": "2026-12-18", "time": "08:30", "platform": "카카오 쇼핑라이브",
  "title": "유러피안 맛 폰타나 특가 홀리데이 컵 스푼 공개",
  "tag": "라이브 한정 특가 이벤트",
  "note": "폰타나 공식스토어 · 파스타소스 토마토/크림/오일 3병(+파스타면·파우치소스 증정) · 혜택가 공개 예정",
  "url": "https://shoppinglive.kakao.com/live/62639",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261208144044_512e5145444c4a1cbdd193b77259bed7.jpg?type=thumb&opt=R1080x1080"},
 {"id": "lv-20261218-12", "date": "2026-12-18", "time": "10:00", "platform": "카카오 쇼핑라이브",
  "title": "농협안심한우 1++ 불고기 홈파티 인기 소고기 모음전",
  "tag": "구매인증&소통왕 이벤트",
  "note": "케이푸드 · 농협안심한우 1++등급 불고기 200g×3팩 외 인기 소고기 모음전 · 혜택가 공개 예정",
  "url": "https://shoppinglive.kakao.com/live/61979",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20250721164523_3d0d27dc4cc74ca28f24bfe373353112.jpg"},
 {"id": "lv-20261218-13", "date": "2026-12-18", "time": "10:00", "platform": "카카오 쇼핑라이브",
  "title": "바디랩 99% 고소!담백! 국산 콩 순수두유 라이브",
  "tag": "카쇼라 최대 45% 할인율",
  "note": "주식회사 바디랩 · 검은콩/서리태/귀리두유 1+1 외 무첨가 국산콩 두유 모음 · 혜택가 공개 예정",
  "url": "https://shoppinglive.kakao.com/live/62691",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261203160941_2b71266321a94ae09e1f572213f46b4f.jpg?type=thumb&opt=R1080x1080"},
 {"id": "lv-20261218-14", "date": "2026-12-18", "time": "11:30", "platform": "카카오 쇼핑라이브",
  "title": "안드로스 프랑스 땅콩버터 100%/크리미/크런치",
  "tag": "구매인증 크리미스틱 증정",
  "note": "시몬하우스 · 안드로스 비넛츠 땅콩버터 100%/크리미/크런치 무첨가·무가당 모음 · 혜택가 공개 예정",
  "url": "https://shoppinglive.kakao.com/live/62527",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261130104802_c23e8fb4e5624b0cb3a83b20398ef66e.jpg?type=thumb&opt=R1080x1080"},
 {"id": "lv-20261218-15", "date": "2026-12-18", "time": "19:00", "platform": "카카오 쇼핑라이브",
  "title": "라꽁비에뜨&에쉬레 버터 홈파티를 위한 미식 플레이트",
  "tag": "주문인증+소통왕 이벤트",
  "note": "치즈앤푸드CNF · 라꽁비에뜨 & 프리차드 기버터 홈파티 미식 플레이트 · 혜택가 공개 예정",
  "url": "https://shoppinglive.kakao.com/live/62640",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209094857_232aaa64d8d64684a0c15b4591166c9d.jpg?type=thumb&opt=R1080x1080"},
 {"id": "lv-20261218-16", "date": "2026-12-18", "time": "20:30", "platform": "카카오 쇼핑라이브",
  "title": "BBQ스모크바베큐치킨X3세트 최대 57% 할인 특가!",
  "tag": "톡채널 친구 500원 할인",
  "note": "BBQ 본사 직영 · 스모크 바베큐 치킨 560g(4개입) × 3세트 외 골라담기 · 혜택가 공개 예정",
  "url": "https://shoppinglive.kakao.com/live/62528",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261130124150_83d5162c69bf4b96acf7b123992acc6b.png?type=thumb&opt=R1080x1080"},
 {"id": "lv-20261218-17", "date": "2026-12-18", "time": "10:00", "platform": "카카오 쇼핑라이브",
  "title": "하기스 연말 결산 빅세일! 네이처/밤부/맥스드라이 외",
  "tag": "구매왕 백화점 상품권 찬스 · 만원쿠폰+페이할인",
  "note": "유한킴벌리 직영 스토어 · 하기스 네이처/밤부/맥스드라이 2+2팩 특가 외 · 혜택가 공개 예정",
  "url": "https://shoppinglive.kakao.com/live/62701",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209112754_c2f53340d15c4fce8937e452e58e9f34.jpg?type=thumb&opt=R1080x1080"},
]

ids = {x['id'] for x in d['lives']}
for lv in new_lives:
    assert lv['id'] not in ids, lv['id']
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda x: (x['date'], x['time']))

d['updatedAt'] = UPDATED
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)

c = collections.Counter(x['checked'] for x in d['deals'])
print('updated', len(done), 'deals')
print('checked dist:', dict(sorted(c.items())))
print('deals', len(d['deals']), 'lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('updatedAt', d['updatedAt'])
