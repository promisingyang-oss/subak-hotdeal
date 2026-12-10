import json, copy, re

P = '/workspace/subak-hotdeal/deals.json'
OUT = '/workspace/subak-hotdeal/work/draft_part1.json'
d = json.load(open(P))

NOW = '2026-12-11 07:15'
ISO = '2026-12-11T07:15:00+09:00'
WK_ISO = '2026-12-11T07:12:00+09:00'

# ---------- 1) deals ----------
deals = [copy.deepcopy(x) for x in d['deals']]
byid = {x['id']: x for x in deals}

# (id, 확인시각, 상세 메모)  — 실제 페이지에서 확인한 값
checked = [
 ('new-20261208-4',  '07:11', '무신사: 40,000원·47% → 21,330원 · 리뷰 4.9(67) · 오늘 22시 결제 시 내일(토) 도착보장 → 유지'),
 ('new-20261201-01', '07:11', 'G마켓: 20,900원·14% → 17,900원 · 무료배송 롯데택배 · 12/12(토) 89% → 유지'),
 ('new-20261129-37', '07:11', '카카오톡딜: 33,000원·13% → 28,500원~ · 무료배송 · 누적구매 819 → 유지'),
 ('new-20261203-05', '07:11', '무신사: 79,000원·55% → 35,700원 · 리뷰 5(5) → 유지'),
 ('new-20261208-1',  '07:11', '오늘의집: 82,000원·27% → 59,800원 · 무료배송 · 12/15(화) 93% → 유지'),
 ('new-20261204-01', '07:11', '오늘의집: 89,700원·24% → 67,500원 · 무료배송 · 12/15(화) 90% → 유지'),
 ('new-20261129-30', '07:11', '오늘의집: 68,000원·36% → 43,500원 · 무료배송 · 12/15(화) 95% → 유지'),
 ('new-20261201-10', '07:11', '오늘의집: 45,000원·46% → 23,900원 · 무료배송 · 12/14(월) → 유지'),
 ('new-20261129-20', '07:11', '오늘의집: 27,900원·21% → 21,900원 · 무료배송 · 12/15(화) 88% → 유지'),
 ('new-20261202-08', '07:11', '29CM: 49,800원·49% → 25,420원 · 배송 3,000원(6만↑ 무료) → 유지'),
 ('new-20261129-18', '07:11', '오늘의집: 109,000원·24% → 82,000원 · 무료배송 · 12/15(화) 93% → 유지'),
 ('new-20261129-06', '07:11', '오늘의집: 6,500원·20% → 5,200원 · 배송 3,000원(3만↑ 무료) · 12/15(화) 99% → 유지'),
 ('meokkaebi-05',    '07:11', '오늘의집: 43,800원·54% → 19,900원 · 무료배송 · 12/16(수) 99% → 유지'),
 ('new-20261207-03', '07:11', '무신사: 29,900원·72% 쿠폰적용가 → 8,420원 · 리뷰 5(4) → 유지'),
 ('new-20261201-19', '07:13', 'G마켓: 25,800원·5% → 24,510원 쿠폰가 · 무료배송 CJ택배 → 유지'),
 ('new-20261129-05', '07:13', '오늘의집: 125,000원·12% → 108,900원 · 무료배송 · 12/14(월) → 유지'),
 ('ohou-new-13',     '07:13', '오늘의집: 16,200원·19% → 13,000원 · 무료배송 · 12/17(목) 92% → 유지'),
 ('ohou-new-12',     '07:13', '오늘의집: 16,500원·27% → 11,900원 · 배송 3,500원 선결제 · 12/15(화) 99% → 유지'),
 ('ohou-new-10',     '07:13', '오늘의집: 23,900원·44% → 13,230원 · 무료배송 · 12/15(화) 93% → 유지'),
 ('new-20261201-20', '07:13', 'G마켓: 17,600원·20% → 14,080원 · 12/14(월) 출발 → 유지'),
 ('ohou-new-09',     '07:13', '오늘의집: 28,000원·39% → 17,000원 · 배송 3,000원(7만↑ 무료) · 12/15(화) 88% → 유지'),
 ('new-20261201-14', '07:13', 'G마켓: 26,500원·20% → 21,200원 쿠폰가 · 오늘출발 · 12/12(토) 68% → 유지'),
 ('ohou-new-07',     '07:13', '오늘의집: 79,200원·57% → 33,900원 · 무료배송 · 12/15(화) 94% → 유지'),
 ('ohou-new-06',     '07:13', '오늘의집: 12,800원·7% → 11,800원 · 무료배송 · 12/16(수) 99% → 유지'),
 ('ohou-new-05',     '07:13', '오늘의집: 98,000원·35% → 63,000원 · 무료배송 · 12/15(화) 94% → 유지'),
 ('ohou-new-04',     '07:13', '오늘의집: 77,960원·52% → 36,700원 · 무료배송 · 12/15(화) 92% → 유지'),
]
# 미확인 1건: 값이 화면에 없어 checked 유지, 메모만 남김
unverified = [('new-20261210-1', '07:13', '무신사: 가격 텍스트 미표시(JS 렌더링) — 확인 불가, checked 유지')]

for i, t, msg in checked:
    x = byid[i]
    stamp = '2026-12-11 ' + t
    x['sourceNote'] = x['sourceNote'] + ' · ' + stamp + ' 재확인(' + msg + ')'
    x['checked'] = stamp

for i, t, msg in unverified:
    x = byid[i]
    x['sourceNote'] = x['sourceNote'] + ' · 2026-12-11 ' + t + ' 확인 시도(' + msg + ')'

# ---------- 2) lives ----------
lives = [copy.deepcopy(x) for x in d['lives']]
now_hm = '07:15'
lives = [x for x in lives if not (x['date'] < '2026-12-11' or (x['date'] == '2026-12-11' and x['time'] < now_hm))]

K = '카카오 쇼핑라이브'
N = '네이버 쇼핑라이브'
new_lives = [
 {"id":"lv-20261211-161","date":"2026-12-11","time":"10:00","platform":K,
  "title":"폴로 랄프 로렌 칠드런 신학기 책가방·의류 추천!","tag":"포미쿠폰+10% 적립",
  "note":"폴로 랄프 로렌(키즈) 공식 스토어 · 로고 백팩 앤 슈즈 백 세트(2color) · 라이브 혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/62906",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261202161939_f3ec768cb2124a3e88e93fa4bf570114.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261211-171","date":"2026-12-11","time":"17:00","platform":K,
  "title":"제주 타이벡감귤 한박스 만원초반대 초특가라이브","tag":"라이브 중에만 10명 추첨",
  "note":"청년상점 · 제주 타이벡감귤 한 박스 특가 · 혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/62731",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261117002717_e0e5a99e1fe745dea1d56b317e1fb576.png?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261211-201","date":"2026-12-11","time":"20:30","platform":K,
  "title":"베네통키즈 자켓 아우터 언더웨어까지 카쇼라 특가","tag":"톡채널 쿠폰+구매인증 사은품",
  "note":"SLSI · 베네통키즈 자켓·아우터·언더웨어 모음전 · 혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/62529",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209195117_9b2b605808b54a788519d756dd4781e8.png?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261211-111","date":"2026-12-11","time":"11:00","platform":N,
  "title":"[라이브혜택] 어른도 아이도 좋아하는 도라지청 어묵볶음 꿀맛 레시피!","tag":"중복 10% 할인+2,000원 쿠폰",
  "note":"힘가네 배 도라지청·약도라지청 국산 650g · 무료배송 · 겨울 기침철 아이 간식 레시피",
  "url":"https://shoppinglive.naver.com/livebridge/2123360",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMDdfMjIz/MDAxNzk2NjEzMTY0NjU5.TbWDUCJSphPEbgFn8j2-V_CSLHg-3kNDWu_BjsMlCbAg.vEcQZE4GsNyIE73yRij8rg6uH4oDtBO0r5ag8JsBOlwg.JPEG/image.jpg?type=w600_q90"},
 {"id":"lv-20261214-083","date":"2026-12-14","time":"08:30","platform":K,
  "title":"크리스마스엔 나랑드사이다! 톡채널 쿠폰+주문인증 이벤트","tag":"주문인증 이벤트 총 15명 증정",
  "note":"동아오츠카 · 라인바싸 500ml 무라벨 3종(20입+20입) 총 2박스 분리배송 · 혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/62338",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261022161631_a12df1d81e314b2cbee8daf030f1e95a.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261214-101","date":"2026-12-14","time":"10:00","platform":K,
  "title":"드시모네x민화마켓 연말 감사선물은 드시모네","tag":"전구매 요거트&보냉백 증정",
  "note":"드시모네 베이비 스텝1 6BOX(6개월분)+스텝2 15일분 · 징크시럽&요거트 증정 · 혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/62348",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261124133758_8b298a13f18947f39695e1df4c5b02a2.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261214-102","date":"2026-12-14","time":"10:00","platform":K,
  "title":"멜리코코 26FW 신상 카쇼라 톡딜위크 특가","tag":"라이브 한정 사은품 증정",
  "note":"26 F/W 신상 기모맨투맨·패딩·후리스팬츠·조거팬츠 최대 ~55% · 혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/62643",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261202164650_3d5963cdee574e448c7fb4973ccd6dc4.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261214-1131","date":"2026-12-14","time":"11:30","platform":K,
  "title":"온더고로 완성하는 맛있고 따뜻한 연말!","tag":"온더고 최대 45% 할인",
  "note":"아워홈 공식몰 · 온더고 간편 도시락 12팩 세트(제육·함박·차돌깍두기·파스타 등)",
  "url":"https://shoppinglive.kakao.com/live/62340",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261124155453_573e9c162044403198f3da6afedac820.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261216-1131","date":"2026-12-16","time":"11:30","platform":K,
  "title":"밀크베이비 메리크리스마스 카카오 LIVE 초특가!","tag":"라이브 특가+사은품+무료배송",
  "note":"등원룩·상하복·실내복·티셔츠·레깅스·점퍼 등 크리스마스 준비 모음전 · 혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/62628",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261202104349_e815fa9314dc44089692acb2d459052b.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261217-103","date":"2026-12-17","time":"10:30","platform":N,
  "title":"[블루밍][선착특가] ~50% 무스텔라 홀리데이+세일 LIVE","tag":"선착순 특가 ~50%",
  "note":"무스텔라 · 이드라베베 바디로션 등 홀리데이 세트 · 무료배송",
  "url":"https://shoppinglive.naver.com/livebridge/2090595",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMTBfNjAg/MDAxNzk2ODY2NTMyMDg4.2T3IA7PbifQt-wR6GeVn6pN1PH8h-pdyjMrtQ2QNQCsg.o8Vpf3Ris0WT0Yy8qD2dKIkex-pNT3pGHmWVy6-lQ30g.JPEG/image.jpg?type=w600_q90"},
 {"id":"lv-20261217-111","date":"2026-12-17","time":"11:00","platform":N,
  "title":"[블루밍] 초이락샵 12월 헬로카봇 산타의 선물 라이브 63% 세일!","tag":"최대 63% 할인",
  "note":"초이락샵 · 헬로카봇 완구 산타의 선물 특가전 · 무료배송",
  "url":"https://shoppinglive.naver.com/livebridge/2081297",
  "image":"https://g-selected.pstatic.net/MjAyNjExMTdfMTYx/MDAxNzk0ODg0MDI4OTc4.XpMwXYi_RaAaiVynBj94N-RST8iMNuza8crQopPdh2Eg.p32RrlewVKEzq-uPlidS_GVupoXgTLbfgFwLFb0LUoUg.JPEG/image.jpg?type=w600_q90"},
 {"id":"lv-20261217-112","date":"2026-12-17","time":"11:00","platform":N,
  "title":"마더케이 오늘끝딜 — 출산&육아템 총출동, 놓치면 내년!","tag":"오늘끝딜",
  "note":"마더케이 · 스탠드 세척용품 세트 등 출산·육아템 · 배송 3,000원",
  "url":"https://shoppinglive.naver.com/livebridge/2085651",
  "image":"https://g-selected.pstatic.net/MjAyNjExMjVfMjg1/MDAxNzk1NTY5MDIwODYw.Apf5nqjRYZrhPphHICAEbwEMUPe2JtTnw9XYBegsecIg.Pz9Z5qHX32_buNf11V_obQZrPXmIwnEaoWIdz_BFFM0g.JPEG/image.jpg?type=w600_q90"},
 {"id":"lv-20261217-113","date":"2026-12-17","time":"11:00","platform":N,
  "title":"[홀리데이+세일] 도노도노 사계절 낮잠이불 핫딜, 방송 중에만 가방 증정!","tag":"방송 중 가방 증정",
  "note":"도노도노 사계절 낮잠이불 · 무료배송",
  "url":"https://shoppinglive.naver.com/livebridge/2089464",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMDdfMTg2/MDAxNzk2NjEzNjA0NTE5.wEgg6vfqhJBgy_JvrX1G42E5IovRzI4BckMQbs9nT2kg.ZMO8cPb8sePB3GzHY9ieg_BRjSRR2gurkSM66aHumTwg.JPEG/image.jpg?type=w600_q90"},
 {"id":"lv-20261217-114","date":"2026-12-17","time":"11:00","platform":N,
  "title":"레고 크리스마스 - 키즈 선물 추천","tag":"한정 사은품 증정",
  "note":"레고 공식스토어 · 레고 스페셜 40809 크리스마스 진저브레드 하우스 외 · 배송 3,000원",
  "url":"https://shoppinglive.naver.com/livebridge/2108831",
  "image":"https://g-selected.pstatic.net/MjAyNjExMjNfMjc3/MDAxNzk1Mzk3MzcxMjk2.-Y83SghW5efP153WMIFzXRePn9XbkTJ3GxiWWF6zE48g.KBUooqBSrifP48gFCL3pjZWAHOi3iAODlAbpvm7e0c0g.JPEG/image.jpg?type=w600_q90"},
 {"id":"lv-20261217-115","date":"2026-12-17","time":"11:00","platform":N,
  "title":"[블루밍][싸이벡스] 올해 마지막 LIVE, NEW 유모차 론칭","tag":"신제품 론칭 라이브",
  "note":"싸이벡스 코리아 · NEW 유모차·카시트 론칭 특가 · 배송 4,000원",
  "url":"https://shoppinglive.naver.com/livebridge/2118936",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMDRfMjg1/MDAxNzk2MzUyMDUyNDkw.bc_QHhECYZLN7amImaeb1ijoCS5QUzAn5HQF1bBrTtsg.CfYvrZs5AFxKxZQCNsdMnMA03uak_VQT4CKyGYYgzkMg.JPEG/image.jpg?type=w600_q90"},
]

existing = {x['id'] for x in lives}
for n in new_lives:
    assert n['id'] not in existing, n['id']
lives.extend(new_lives)
lives.sort(key=lambda x: (x['date'], x['time']))

# ---------- 3) weekend ----------
weekend = [copy.deepcopy(x) for x in d['weekend']]
w = {x['id']: x for x in weekend}

w['wk-27']['weekendNote'] = (
 "광화문 마켓 (일~목) 17:30~22:00, (금·토) 17:30~22:30 · 입장 무료 · 크리스마스 소품·먹거리 부스와 포토존, 세종로공원까지 확장 · "
 "12.12(토) 서울윈터페스티벌 통합 개막식 18:00 광화문광장 특설무대(서울시 공식 페이지 12/10 수정본 — K-댄스 퍼포먼스 본선 1차 18:00~19:10, 뮤지컬 갈라쇼·빛 퍼레이드·시민합창단·점등식, 무료) · "
 "같은 날 청계천 서울빛초롱축제 18:00~23:00 무료(도보 10분) · 서울라이트 광화문 미디어파사드 (일~목) 17:30~21:30, (금·토) 17:30~22:00, 공연모드 매시 20분·50분 · "
 "야외 저녁 행사라 12/12(토) -2~5도·12/13(일) 0~7도(밤 이슬비) 대비 · 2026-12-11 07:10 서울시 문화본부 공지로 개막식 시각 재확인(이전 12/7 공지의 19:00 표기에서 18:00으로 정정)")
w['wk-27']['checked'] = '2026-12-11 07:10'

w['wk-29']['weekendNote'] = (
 w['wk-29']['weekendNote'] +
 " · 2026-12-11 07:10 재확인(서울시 공공서비스예약: 이용 12.12~12.13·무료·선착순 20명·1회 2~4명, 접수 2026.12.10 14:00~12.11(금) 17:00 마감 — 오늘이 예약 마지막 날, 공연 예약자는 전시 관람 예약 없이 입장, 보호자 포함 인원으로 신청)")
w['wk-29']['checked'] = '2026-12-11 07:10'

new_wk = {
 "id": "wk-34",
 "title": "서울어린이대공원 '산타마을과 눈꽃축제'",
 "place": "서울 광진 · 서울어린이대공원 후문 일대(능동로 216 · 7호선 어린이대공원역 1번 출구/5호선 아차산역 4번 출구)",
 "period": "2026.12.4 ~ 12.27",
 "weekendNote": "무료 · 산타마을 포토존과 크리스마스 트리 점등(해 지는 시간 점등) 상시 운영 — 이번 주말(12/12~13)은 포토존 중심 · 프리마켓(12.19~20 11:00~16:00)과 버스킹·소품 클래스(12.19~20, 사전예약 유료 3,000원)는 12/19~20에만 운영 · 공원 자체는 매일 05:00~22:00 개장, 놀이기구·눈썰매장은 별도 유료 · 2026-12-11 07:11 서울시 정원도시국·어린이대공원 공지로 확인",
 "category": "팝업",
 "ages": ["infant", "toddler", "kids", "family"],
 "fee": "무료 (놀이기구·체험 일부 유료)",
 "url": "https://parks.seoul.go.kr/story/news/detailView.do?bIdx=3888&key=2604070028",
 "image": "",
 "checked": "2026-12-11 07:11",
}
weekend.append(new_wk)

# ---------- 4) weekendNote ----------
weekendNote = (
 "2026-12-11 07:12 기준 · 이번 주말 12/12(토)~12/13(일) 수원 영통구 예보는 토요일이 구름 조금(-2~5도, 강수확률 0%, 밤 흐림 0%)으로 나들이하기 가장 좋고, "
 "일요일은 흐림에 낮 강수확률 0~35%지만 밤 19시부터 이슬비(밤 강수확률 74%, 0~7도)라 낮 일정은 괜찮고 저녁 야외는 우산을 챙기세요. 금요일 12/11은 이슬비(강수 61%, 2~8도)입니다. "
 "미세먼지는 경기남부 PM10·PM2.5 모두 '보통'(12/12 예보 · AirKorea 12/11 05:00 발표)이고 12/13 예보는 아직 제공되지 않았습니다. "
 "12/12(토) 추천 — 서울윈터페스티벌 통합 개막식 18:00 광화문광장(빛 퍼레이드·점등식, 무료)과 서울라이트 광화문·광화문 마켓(토요일 17:30~22:30)·서울빛초롱축제(청계천 18:00~23:00), "
 "DDP 〈2026 전국민 AI 페스티벌〉(무료, 10:00~17:00), 서울물재생체험관 '2026 물재생 즐겨찾기'(무료, 12:00~17:00, 공연 〈루돌프의 크리스마스〉 12:00·14:30 — 예약 오늘 12/11 17:00 마감), "
 "서울식물원 겨울축제 '헤세의 정원'(12/13까지), 서울숲 '정원이 즐겁다'(10:00·14:00, 회당 12명 선착순), 국토발전전시관 ROOM7, 안성맞춤 선물공장 캔들 만들기, "
 "별마당 도서관 서울시향 크리스마스 콘서트(20:00, 무료·예매 없음), 서울어린이대공원 '산타마을과 눈꽃축제' 포토존(무료). "
 "12/13(일) 추천 — 서울식물원 '헤세의 정원' 마지막 날(14:00 서울시향 현악 4중주, 무료), 물재생 즐겨찾기(마술 퍼포먼스 〈산타 할아버지의 선물〉), 왕십리 갤러리허브 '안녕 다름, 안녕 닮음'(14:00까지), "
 "남산골한옥마을 야간 방탈출 마지막 날, 국립과천과학관 상설전시관·유아체험관(첨단기술관 12/7~12/21 휴관), 서울어린이대공원 산타마을. "
 "경기도어린이박물관은 이번 주말이 무료운영일이 아니라 4,000원(경기도민 2,000원)입니다. "
 "겨울 야외 프로그램은 방문 전 주최 측 공지로 운영 여부를 확인하세요. "
 "날씨 출처: \uf8ff Weather(Apple WeatherKit) — https://developer.apple.com/weatherkit/data-source-attribution/ · 미세먼지 출처: AirKorea — https://www.airkorea.or.kr/"
)

sourcesNote = (
 "2026-12-11 07:00 회차 파트1. 핫딜: 가장 오래된 순환 구간(2026-12-10 21:24~22:15 확인분 35건, 쿠팡 21·비쿠팡 14) 중 비쿠팡 14건을 판매처 페이지(오늘의집 store.ohou.se, G마켓 item.gmarket, 무신사 musinsa.com, 29CM, 카카오톡딜)에서 직접 열어 확인 — 가격 변동·품절·종료 0건, 교체 0건. "
 "순환 구간 다음 순번인 12/10 23:0x 확인분 중 비쿠팡 12건도 함께 확인해 총 26건 확인 + 1건(무신사 가격 텍스트 미표시)은 checked 유지. "
 "쿠팡: 이번 회차에도 상품 상세가 403 '요청하신 페이지의 사용권한이 없습니다'로 막혀(홈은 정상, /np/search·상품 상세 모두 거절) 순환 구간의 쿠팡 21건은 checked 시각을 덮어쓰지 않고 유지. "
 "라이브: 네이버 쇼핑라이브 캘린더(키즈 dc:6·푸드 dc:2) 12/11~12/17, 카카오 쇼핑라이브 캘린더 12/11~12/16(12/17 탭 미오픈)을 확인. 07:15 기준 이미 시작한 방송 없음(오늘 첫 방송 08:30 CJ제일제당). "
 "네이버 12/12·12/13·12/17 키즈는 각 1·0·7건으로 신규 확인, 12/11 키즈 11건은 기존 목록에 모두 있었고 푸드에서는 도라지청 1건 추가. 카카오는 12/11 3건·12/14 4건·12/16 1건 추가. "
 "주말: Apple Weather 수원 영통구(37.2411,127.1776) 예보와 AirKorea 미세먼지, 서울시 문화본부·정원도시국·서울시 공공서비스예약·어린이대공원 공지로 갱신."
)

out = {
 "updatedAt": ISO,
 "deals": deals,
 "lives": lives,
 "weekendUpdatedAt": WK_ISO,
 "weekendNote": weekendNote,
 "weekend": weekend,
 "sourcesNote": sourcesNote,
}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
print('deals', len(deals), 'lives', len(lives), 'weekend', len(weekend))
print('checked updated', len(checked), 'unverified', len(unverified))
