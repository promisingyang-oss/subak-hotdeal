import json, copy, collections

src = 'subak-hotdeal/deals.json'
d = json.load(open(src))
deals = d['deals']

CHK = {
 'coupang-new-03': ('07:06', '9,900원(60%, 정가 25,000원·100g당 330원) 유지 · 무료배송 · 12/15(월) 도착 예정 · 상품평 465'),
 'new-20261130-16': ('07:07', '와우할인가 29,610원(35%, 정가 46,240원)·일반 32,900원(28%) 유지 · 무료배송 · 상품평 232'),
 'new-20261130-18': ('07:09', '7,850원(27%, 정가 10,900원·100g당 785원) 유지 · 오늘(12/9) 도착'),
 'new-20261208-6': ('07:10', '14,900원(42%, 25,900원)·무료배송 유지 · 12/11 이내 도착 90%'),
 'ohou-new-05': ('07:10', '63,000원(35%, 98,000원)·무료배송 유지 · 리뷰 1,690 · 12/11 이내 도착 94%'),
 'ohou-new-06': ('07:10', '11,800원(7%, 12,800원)·무료배송 유지'),
 'ohou-new-07': ('07:10', '33,900원(57%, 79,200원)·특가·무료배송 유지'),
 'ohou-new-09': ('07:10', '17,000원(39%, 28,000원) 유지 · 배송비 3,000원(7만원 이상 무료)'),
 'ohou-new-10': ('07:10', '13,230원(44%, 23,900원)·무료배송 유지 · 리뷰 587'),
 'ohou-new-12': ('07:10', '11,900원(27%, 16,500원) 유지 · 배송비 3,500원'),
 'ohou-new-13': ('07:10', '13,000원(19%, 16,200원)·무료배송 유지'),
 'new-20261205-01': ('07:10', '8,900원(69%, 28,800원)·무료배송 유지 · 리뷰 11,960'),
 'new-20261205-03': ('07:10', '11,200원(62%, 29,900원)·특가·무료배송 유지'),
 'meokkaebi-01': ('07:10', '25,900원(37%, 41,160원)·무료배송 유지 · 치즈·버터 구매 1위'),
 'meokkaebi-03': ('07:10', '17,900원(30%, 25,700원)·무료배송 유지 · 내일(목) 도착'),
 'meokkaebi-05': ('07:10', '19,900원(54%, 43,800원)·무료배송 유지'),
 'meokkaebi-06': ('07:10', '17,900원(19%, 22,200원)·무료배송 유지'),
 'new-20261129-12': ('07:11', '할인가 12,950원 유지(기존가 15,600원·표기 할인률 16%) · 12/14(월) 출발 예정으로 변경'),
 'cm29-02': ('07:11', '26,900원(18%, 32,900원) 유지 · 배송비 3,000원(7만원 이상 무료)'),
 'cm29-06': ('07:11', '19,800원(17%, 23,900원) 유지 · 리뷰 207'),
 'cm29-07': ('07:11', '42,900원(16%, 50,900원) 유지'),
 'new-20261130-09': ('07:11', '와우할인가 17,420원(45%, 31,900원)·일반 17,960원(43%) 유지 · 상품평 2,532'),
 'coupang-new-05': ('07:15', '9,480원(5%, 정가 9,980원·100g당 1,042원) 유지 · 오늘(12/9) 도착 · 상품평 289,669 (쿠팡 검색 목록에서 확인)'),
 'new-20261129-27': ('07:15', '15,640원(21%, 정가 20,000원·100ml당 326원) 유지 · 무료배송 · 내일(12/10) 도착 예정 · 상품평 9,972 (쿠팡 연관 상품 목록에서 확인)'),
 'new-20261130-13': ('07:13', '16,900원(36%, 26,500원·100ml당 704원) 유지 · 무료배송 · 내일(12/10) 도착 · 상품평 185'),
}

new_deal = {
 'id': 'new-20261209-1',
 'name': '페이퍼플레인키즈 아동용 패딩 부츠 (겨울 방한 아동 부츠)',
 'brand': '페이퍼플레인키즈',
 'price': 17810,
 'was': 39900,
 'disc': 55,
 'unitLabel': '', 'unitValue': None, 'unitBase': None, 'unitWord': '',
 'badges': ['무료배송'],
 'condition': '쿠폰할인 17,810원(정가 39,900원) · 와우 무료배송·무료반품 · 내일(목) 12/10 도착 · 평점 4.5(리뷰 2,417)',
 'source': '쿠팡',
 'sourceNote': '55% 쿠폰할인 17,810원(정가 39,900원) · 와우 무료배송·무료반품 · 내일(12/10) 도착 · 평점 4.5(리뷰 2,417) · 2026-12-09 07:12 쿠팡 검색 목록·상품 페이지 확인',
 'checked': '2026-12-09 07:12',
 'url': 'https://www.coupang.com/vp/products/6146829266',
 'refUrl': '',
 'note': '스트링 조임 겨울 패딩 부츠. 교체사유: 페이퍼플레인키즈 스트링 패딩 부츠가 23,810원(41%)에서 26,800원(34%)으로 2,990원 인상.',
 'ages': ['kids'],
 'cat': '키즈',
 'emoji': '🥾',
 'image': 'https://thumbnail.coupangcdn.com/thumbnails/remote/657x657q90trim/image/retail/images/347388714057028-83bfc662-e21f-49c7-9949-bb23ba4bdf1d.jpg',
 'addedAt': '2026-12-09T07:12:00+09:00',
}

out = []
for x in deals:
    if x['id'] == 'new-20261130-10':
        out.append(new_deal)
        continue
    if x['id'] in CHK:
        t, txt = CHK[x['id']]
        x = copy.deepcopy(x)
        x['checked'] = '2026-12-09 ' + t
        x['sourceNote'] = x['sourceNote'] + ' · 2026-12-09 ' + t + ' 재확인(' + txt + ')'
        if x['id'] == 'new-20261129-12':
            x['condition'] = '무료배송 · 5kg · 12/14(월) 출발 예정'
        if x['id'] == 'coupang-new-03':
            x['condition'] = '무료배송 · 로얄과 12brix · 3kg 산지직송 · 12/15(월) 도착 예정'
        if x['id'] == 'new-20261130-13':
            x['condition'] = '무료배송 · 200ml 6종 12개 · 내일(목) 12/10 도착 · 상품평 185'
    out.append(x)
deals = out

NV = 'https://g-selected.pstatic.net'
lives_new = [
 {'id':'lv-20261215-1','date':'2026-12-15','time':'10:00','platform':'네이버 쇼핑라이브',
  'title':'마더케이&LULUX💛분유제조기 외 신상 특가+혜택은 더 크게!','tag':'',
  'note':'루룩스 자동 분유제조기 포트(0.1g/10ml 자유조제·내장저울) 385,000원 → 299,000원(22%) · 배송비 3,000원',
  'url':'https://shoppinglive.naver.com/livebridge/2085648',
  'image':NV+'/MjAyNjExMjVfMzAw/MDAxNzk1NTY4Mzc4MzIw.jRWWtph0iK14mczSANbadq_x13EzcVEkTJfyB9_WUjog.2wytviJSrXBsCLjYQiWlJeYNNuna5c087FoNSqSkQIwg.JPEG/image.jpg?type=w600_q90'},
 {'id':'lv-20261215-2','date':'2026-12-15','time':'10:30','platform':'네이버 쇼핑라이브',
  'title':'블루밍데이즈x도노도노 기저귀갈이대&신생아 아기침대 핫딜+최대증정 LIVE','tag':'방송 중 증정 GIFT 🎁',
  'note':'도노도노 4세대 아기 트롤리 기저귀 갈이대+방수패드 세트 225,000원 → 198,000원(12%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2089447',
  'image':NV+'/MjAyNjEyMDRfMTYw/MDAxNzk2MzY5MDk0NjQ2.Q0Lt42q_Xeph2Uu1WGIRNt7IzOyggQ63m7LRD5gAqaQg.5c5izo7dWec3lp6XCrD3FEgeL5Xrlu6roysC4j-tmh0g.JPEG/image.jpg?type=w600_q90'},
 {'id':'lv-20261215-3','date':'2026-12-15','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[홀리데이+세일]✨PARKLON WEEK LIVE✨','tag':'알림받기 할인 쿠폰 필수',
  'note':'파크론 층간소음매트 셀프시공 아기 거실 롤매트 샌드스톤 17T 50x50 18,950원 → 10,950원(42%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2084401',
  'image':NV+'/MjAyNjEyMDFfMjc2/MDAxNzk2MTEyMDQ0MDIw.N25593ploh4Ld22_tA82gGxNG6XbR4k-tsWRLy3Cvcsg.HHfkmFLyBib5xoTp-KQDK85uH29I4wQ3RdlBxbbPAnMg.JPEG/image.jpg?type=w600_q90'},
 {'id':'lv-20261215-4','date':'2026-12-15','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'핑크퐁 크리스마스 선물 할인전🎄🎁','tag':'',
  'note':'[핑크퐁] 한글·영어 학습 완구 한글버스 37,900원 · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2085608',
  'image':NV+'/MjAyNjEyMDFfODg/MDAxNzk2MDg4Njk5OTU4.e-gYROd5XFqghMxO7UdNJMVBkhZ1gnMQk5OBjTsMMEEg.dR9ln2MDG8q_JkRvYSy9fV-09cC_lucs5aUjz0ZRso0g.JPEG/image.jpg?type=w600_q90'},
 {'id':'lv-20261215-5','date':'2026-12-15','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍]따사룸💙아랫집 걱정 그만! 유아 어린이 실내 층간소음매트','tag':'딱 60분 라이브 전용 특가',
  'note':'따사룸 층간소음 유아 롤매트 마블아이보리 110x50x1.2cm 19,800원 → 11,900원(39%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2087980',
  'image':NV+'/MjAyNjExMTJfNCAg/MDAxNzk0NDUwMTk4MzI5.NtNHabZ7h0N6FAQh8fLsmpL34E9dTsD1jeJ3QUCYRNAg.UlFG71KCtV1c7G0kLo1a_zvWBARuxJvjnWZsuwQK-8Ig.PNG/image.png?type=w600_q90'},
 {'id':'lv-20261215-6','date':'2026-12-15','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍] 루나스토리 크리스마스 토이페스타 장난감 특가+쿠폰할인','tag':'라이브특가+5%쿠폰+네이버쿠폰',
  'note':'특대형 주방놀이 72종 세트 110,000원 → 70,400원(36%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2118814',
  'image':NV+'/MjAyNjEyMDhfNzAg/MDAxNzk2NjkyMzE4Mzcy.IXR5bi7fnpq-HPSV-kd_WmL7DSvFBgRnagiARAVI9f0g.j59btgbQG1r_j7cT7biGJUHvBribWMyZe5ZNo8ujaKUg.JPEG/image.jpg?type=w600_q90'},
 {'id':'lv-20261215-7','date':'2026-12-15','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍] 🎄홀리데이 특가🎄아기치발기/고리장난감/촉감헝겊책~48%','tag':'홀리데이 에디션 출시',
  'note':'보이보이 플라워링 열탕 아기 고리 장난감 16개입 24,900원 → 15,900원(36%) · 배송비 3,000원',
  'url':'https://shoppinglive.naver.com/livebridge/2123517',
  'image':NV+'/MjAyNjEyMDdfMTAy/MDAxNzk2NjIzNjE5MDA4._Up5kPQvI7GVOE1xPRDODO3Zr88RUbm2KQ_By1GvxHUg.-mCRy7OwAg5wqFlVgqKr9DJgnZ1u6hFjaPDQdrUllLsg.PNG/image.png?type=w600_q90'},
 {'id':'lv-20261215-8','date':'2026-12-15','time':'12:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍데이즈] 인체공학적 아기띠&힙시트 에르고베이비 단독 혜택💕','tag':'오직 방송 중에만! 최저가',
  'note':'에르고베이비 힙시트 알타 4color 240,000원 → 199,000원(17%) · 배송비 3,000원',
  'url':'https://shoppinglive.naver.com/livebridge/2095713',
  'image':NV+'/MjAyNjEyMDhfNTA/MDAxNzk2Njg5NDg2MjI2.QwmDfB7i2T0JfU7oTsKB63fq5Gc93ZtTlIwK4YzEaq0g.K1wykobB3Qy2eMb6kZcnbK53Hjzr9lDgBBIgWBBifwcg.JPEG/image.jpg?type=w600_q90'},
 {'id':'lv-20261214-14','date':'2026-12-14','time':'10:00','platform':'카카오 쇼핑라이브',
  'title':'베이비 브레짜 X 카쇼라 2026 마지막 LIVE !','tag':'쿠폰+페이 중복 할인',
  'note':'베이비 브레짜 원스텝 젖병세척기 / 분유제조기 연말결산 특가 · 혜택가 공개 예정',
  'url':'https://shoppinglive.kakao.com/live/62500',
  'image':'https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20260522145551_2c535af7816e495598691b3d00cc21f2.jpg?type=thumb&opt=R1080x1080'},
 {'id':'lv-20261214-15','date':'2026-12-14','time':'11:30','platform':'카카오 쇼핑라이브',
  'title':'[남양] 2026 연말결산 인기맘마 라이브 ~44%','tag':'방송 중 쿠폰 할인+경품',
  'note':'아이엠마더/임페리얼분유XO/산양분유 모음전 + 마더드롭스 기획세트 · 혜택가 공개 예정',
  'url':'https://shoppinglive.kakao.com/live/62463',
  'image':'https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20260714134304_9674a642bf6143e6b689f6432c6423a1.png?type=thumb&opt=R1080x1080'},
]
lives = d['lives'] + lives_new

# weekend: only refresh checked for items opened today
WK = {'wk-08':'07:14','wk-09':'07:14','wk-25':'07:14','wk-29':'07:14','wk-30':'07:14'}
weekend = []
for w in d['weekend']:
    w = copy.deepcopy(w)
    if w['id'] in WK:
        w['checked'] = '2026-12-09 ' + WK[w['id']]
        w['weekendNote'] = w['weekendNote'] + ' · 2026-12-09 07:14 공지 페이지 재확인'
    weekend.append(w)

weekendNote = (
 '2026-12-09 07:14 기준 · 이번 주말 12/12(토)~12/13(일) 수원 영통구 예보는 토요일이 대체로 맑음(-1~7도, 강수확률 0%, 밤은 흐림 0%)으로 야외 나들이에 가장 좋고, '
 '일요일은 이슬비(0~7도, 강수확률 55%·낮 34%·밤 63%)라 오전 실내 코스나 짧은 외출이 낫습니다. 금요일 12/11은 낮 대체로 흐림(강수 0%)이지만 새벽 이슬비 확률 60%입니다. '
 '12/12(토) 추천 — DDP 〈2026 전국민 AI 페스티벌〉(무료, 10:00~17:00, AI 체험존·15:00 정지선 라이브배틀쇼, 12.11~13), '
 "서울물재생체험관 '2026 물재생 즐겨찾기'(무료, 체험 12:30·15:00·공연 12:00·14:30 〈루돌프의 크리스마스〉, 12.12~13), "
 "서울식물원 겨울축제 '헤세의 정원'(12/13까지, 12/12 케이크 만들기·인문학 살롱 11:00·15:00), "
 '안성맞춤 선물공장 크리스마스 캔들 만들기(12/12·12/13, 네이버 예약), '
 '저녁에는 광화문 마켓(17:30~)·서울빛초롱축제(18:00~)와 19:00 서울윈터페스티벌 통합 개막식(빛 퍼레이드·시민합창·20:00 점등), 별마당 도서관 서울시향 크리스마스 콘서트(20:00, 무료·예매 없음). '
 '12/13(일) 추천 — 물재생 즐겨찾기(공연 〈산타 할아버지의 선물〉), 서울식물원 \'헤세의 정원\' 마지막 날(14:00 서울시향 현악 4중주 무료), '
 "왕십리 갤러리허브 '안녕 다름, 안녕 닮음'(12/13 14:00까지, 무료), 국립과천과학관은 상설전시관만 운영(첨단기술관 12.7~12.21 휴관). "
 '미세먼지 예보는 주말 날짜 예보 제공 범위 밖이라 이번 조회에서는 확인하지 못했습니다. 겨울 야외 프로그램은 방문 전 주최 측 공지로 운영 여부를 확인하세요. '
 '날씨 출처:  Weather(Apple WeatherKit) — https://developer.apple.com/weatherkit/data-source-attribution/'
)

ids = [x['id'] for x in deals]
dup = [k for k, v in collections.Counter(ids).items() if v > 1]
lids = [x['id'] for x in lives]
ldup = [k for k, v in collections.Counter(lids).items() if v > 1]

draft = {
 'deals': deals,
 'lives': sorted(lives, key=lambda y: (y['date'], y['time'], y['id'])),
 'weekend': weekend,
 'weekendNote': weekendNote,
 'summary': {
   'updatedAt': '2026-12-09T07:15:00+09:00',
   'dealsCount': len(deals),
   'livesCount': len(lives),
   'weekendCount': len(weekend),
   'dealsChecked': len(CHK),
   'dealsReplaced': ['new-20261130-10 -> new-20261209-1'],
   'dealsUnchecked': ['new-20261203-07 (무신사 가격 텍스트 미노출)'],
   'livesAdded': [x['id'] for x in lives_new],
   'duplicateDealIds': dup,
   'duplicateLiveIds': ldup,
 }
}
json.dump(draft, open('subak-hotdeal/draft_part1.json','w'), ensure_ascii=False, indent=1)
print('deals', len(deals), 'lives', len(lives), 'weekend', len(weekend))
print('dup deals', dup, 'dup lives', ldup)
print('img ok count check pending')
