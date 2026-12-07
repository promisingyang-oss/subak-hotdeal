import json, copy
P='/workspace/subak-hotdeal/deals.json'
d=json.load(open(P))
NOW='2026-12-08 07:07'
ISO='2026-12-08T07:20:00+09:00'

checked_ids = """new-20261202-09 new-20261202-05 new-20261203-08 ggomaggokka-05 new-20261130-15 new-20261130-04 new-20261202-06 ggomayongpum-04 ggomaggokka-02 new-20261206-01 new-20261203-01 meokkaebi-01 new-20261205-01 new-20261205-03 coupang-new-05 ohou-new-13 ohou-new-12 ohou-new-10 ohou-new-09 ohou-new-07 ohou-new-06 ohou-new-05 ohou-new-04 new-20261202-02 new-20261205-04 new-20261130-07 new-20261129-32 new-20261201-07 new-20261130-11 new-20261204-02 ohou-new-01 new-20261130-10 new-20261129-29 new-20261129-18 ohou-new-02 meokkaebi-03 new-20261201-03 new-20261201-05 new-20261130-18 new-20261130-13 new-20261130-16 new-20261130-09""".split()
assert len(checked_ids)==42, len(checked_ids)

byid={x['id']:x for x in d['deals']}
missing=[i for i in checked_ids if i not in byid]
assert not missing, missing

for i in checked_ids:
    x=byid[i]
    x['checked']=NOW
    if i=='new-20261130-09':
        # 퍼기 빨대컵: 16,040(49%) -> 17,420(45%)
        x['price']=17420
        x['disc']=45
        x['sourceNote']=x['sourceNote']+' · 2026-12-08 07:07 재확인(45% 17,420원 — 16,040원에서 1,380원 인상)'
        x['note']=(x['note']+' / 12/8 07:07: 16,040→17,420원(+1,380, 49→45%) 인상, 45% 특가는 유지').strip(' /')
    else:
        x['sourceNote']=x['sourceNote']+' · 2026-12-08 07:07 재확인(가격 유지)'

# ---- lives ----
lives=[x for x in d['lives'] if not (x['date']=='2026-12-08' and x['time']<'07:07')]
new_lives=[
 {"id":"lv-20261208-115","date":"2026-12-08","time":"11:30","platform":"카카오 쇼핑라이브",
  "title":"농협안심한우 1++ 불고기 구이 국거리 모음전 특가","tag":"구매인증&소통왕 이벤트",
  "note":"농협안심한우 1++등급 불고기 200gX3팩 톡딜가 30,000원~ · 라이브혜택가 공개 예정",
  "url":"https://shoppinglive.kakao.com/live/61978",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20250721164523_3d0d27dc4cc74ca28f24bfe373353112.jpg"},
 {"id":"lv-20261208-116","date":"2026-12-08","time":"19:00","platform":"카카오 쇼핑라이브",
  "title":"폴로 랄프 로렌 칠드런 신학기 책가방 최초 공개","tag":"포미쿠폰+10%적립",
  "note":"폴로 랄프 로렌 키즈 8~18세 로고 백팩 앤 슈즈 백 세트(2color) 판매가 299,000원",
  "url":"https://shoppinglive.kakao.com/live/62391",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261202161939_f3ec768cb2124a3e88e93fa4bf570114.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261208-117","date":"2026-12-08","time":"19:00","platform":"카카오 쇼핑라이브",
  "title":"레고 홀리데이 라이브 선물해봐 브릭의 즐거움!","tag":"홀리데이 기프트 증정!",
  "note":"레고 스페셜 40820 대형 산타 미니피겨+홀리데이 기프트 증정 · 4% 76,900원",
  "url":"https://shoppinglive.kakao.com/live/62184",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261120110605_6089ba53108b43d9a30388a30be05a47.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261208-118","date":"2026-12-08","time":"20:30","platform":"카카오 쇼핑라이브",
  "title":"대용량 가열식 가습기 스텐팟 카카오 브랜드딜 라이브","tag":"스텐팟 카톡딜 할인+사은품",
  "note":"스텐팟 6L 올스텐 가열식 가습기(신생아·아기용) 톡딜가 299,000원",
  "url":"https://shoppinglive.kakao.com/live/62308",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261007175628_a9b514d202f2409ba7ef2eb16e8f97a1.jpg?type=thumb&opt=R1080x1080"},
]
existing_ids={x['id'] for x in lives}
for n in new_lives:
    assert n['id'] not in existing_ids
lives.extend(new_lives)
lives.sort(key=lambda x:(x['date'],x['time']))

# ---- weekend ----
wk=[copy.deepcopy(x) for x in d['weekend']]
w={x['id']:x for x in wk}
w['wk-18']['weekendNote']=("토·일 09:30~17:30(발권 마감 16:30) · 상설전시관 성인 4,000원·7~19세 2,000원·7세 미만 무료, 예약 없이 현장 발권 · 월 휴관 · "
 "첨단기술관은 12.7~12.21 재정비로 관람 불가(정식 개관 12.22) — 이번 주말 12/12~13은 상설전시관과 유아체험관만 운영 · "
 "유아체험관(미취학 동반)은 이용 3일 전 21시 온라인 선착순 예약 · 12/8 07:15 재확인(첨단기술관 12.7~12.21 임시휴관·12.22 정식 개관, 상설전시관 정상)")
w['wk-18']['checked']='2026-12-08 07:15'
w['wk-27']['weekendNote']=w['wk-27']['weekendNote'].replace(
 "12.12(토) 18:00 서울윈터페스티벌 통합 개막식",
 "12.12(토) 서울윈터페스티벌 통합 개막식 19:00(축제 공식 12/7 공지, 사전무대 18:00 K-댄스 경연·19:30 스페셜 스테이지·20:00 개막 점등)")
w['wk-27']['weekendNote']=w['wk-27']['weekendNote']+' · 12/8 07:15 재확인(개막식 12/12 19:00로 공식 공지 확인, 마켓·빛초롱은 12.11 개장)'
w['wk-27']['checked']='2026-12-08 07:15'
w['wk-02']['checked']='2026-12-08 07:14'
w['wk-02']['weekendNote']=w['wk-02']['weekendNote']+' · 12/8 07:14 스타필드 하남 페이지 재확인(크리스마스 이벤트 11.19~27.1.17, 매일 10:00~22:00)'
w['wk-21']['checked']='2026-12-08 07:14'
w['wk-21']['weekendNote']=w['wk-21']['weekendNote']+' · 12/8 07:14 광명업사이클아트센터 페이지 재확인(비닐 리;뷰 전시 진행 중)'

new_wk=[
 {"id":"wk-30","title":"2026 전국민 AI 페스티벌 — AI 체험존·로봇 미션·AI 골든벨",
  "place":"서울 중구 · 동대문디자인플라자(DDP) 아트홀 1관·2관(을지로 281)",
  "period":"2026.12.11 ~ 12.13 (10:00~17:00)",
  "weekendNote":"12/12(토)·12/13(일) 10:00~17:00 · 전 연령 무료, 온라인 사전등록은 12/9(수)까지(현장 등록 가능) · 상시 AI 체험존(경진대회 체험존·로봇·AI콘텐츠·기업 부스, 로봇커피·F&B존) · 12/12 10:30 〈AI 호기심 연구소-코코보라〉·15:00 AI 라이브배틀쇼(정지선)·18:00 가족 나이트페스티벌, 12/13 11:00 라이브배틀쇼(말왕)·15:00 마인크래프트 에듀 E-스포츠 경진대회 · DDP 실내라 추운 날 적합 · 문의 02-336-1876",
  "category":"전시·체험","ages":["toddler","kids","family"],"fee":"무료",
  "url":"https://www.ailearn4all.kr/festival/2026_aifestival/","image":"","checked":"2026-12-08 07:16"},
 {"id":"wk-31","title":"2026 서울시향 미라클 서울 — 별빛 아래, 우리의 크리스마스 (10CM 협연)",
  "place":"서울 강남 · 스타필드 코엑스몰 B1 별마당 도서관(삼성역 5번 출구 353m)",
  "period":"2026.12.12 (토) 20:00 (약 70분)",
  "weekendNote":"12/12(토) 20:00 · 무료·예매 없음 · 별도 좌석 없이 서서 관람, 공식 안내는 공연장 혼잡으로 유튜브 생중계 관람 권장 · 지휘 송민규, 10CM 협연(사랑은 은하수 다방에서·쓰담쓰담·Last Christmas) · 캐럴과 호두까기 인형 모음 · 도서관이라 아이와는 앞자리보다 뒤쪽·주변에서 짧게 듣기 좋음 · 주차 15분당 1,500원(5만원 이상 구매 시 1시간 무료) · 문의 1588-1210",
  "category":"공연","ages":["toddler","kids","family"],"fee":"무료",
  "url":"https://www.seoulphil.or.kr/perf/view?calendarDate=&langCd=ko&menuFlag=MFLG0001&perfNo=7855","image":"","checked":"2026-12-08 07:16"},
]
wk.extend(new_wk)

weekendNote=("2026-12-08 07:20 기준 · 이번 주말 12/12(토)~12/13(일) 수원/수도권은 토요일이 대체로 맑음(-1~7도, 강수확률 0%), "
 "일요일은 흐림(2~8도, 강수확률 41%·낮 22%·밤부터 이슬비 가능)입니다. 아침 영하권이라 야외는 11~15시 사이에 짧게, 나머지는 실내 코스로 잡으세요. "
 "12/12(토) 추천 — DDP 〈2026 전국민 AI 페스티벌〉(무료, 10:00~17:00, AI 체험존·15:00 정지선 라이브배틀쇼), "
 "서울물재생체험관 '2026 물재생 즐겨찾기'(무료, 체험 12:30·15:00·공연 12:00·14:30 〈루돌프의 크리스마스〉), "
 "서울식물원 겨울축제 '헤세의 정원'(12/13까지, 12/12 케이크 만들기·인문학 살롱 11:00·15:00), "
 "안성맞춤 선물공장 크리스마스 캔들 만들기(12/12·12/13, 네이버 예약), "
 "저녁에는 광화문 마켓(17:30~)·서울빛초롱축제(18:00~)와 19:00 서울윈터페스티벌 통합 개막식(빛 퍼레이드·시민합창·20:00 점등), "
 "별마당 도서관 서울시향 크리스마스 콘서트(20:00, 무료·예매 없음). "
 "12/13(일) 추천 — 물재생 즐겨찾기(공연 〈산타 할아버지의 선물〉), 서울식물원 '헤세의 정원' 마지막 날(14:00 서울시향 현악 4중주 무료), "
 "왕십리 갤러리허브 '안녕 다름, 안녕 닮음'(12/13 14:00까지, 무료), 국립과천과학관은 상설전시관만 운영(첨단기술관 12.7~12.21 휴관). "
 "미세먼지 예보는 주말 날짜 예보 제공 범위 밖이라 이번 조회에서는 확인하지 못했습니다. 겨울 야외 프로그램은 방문 전 주최 측 공지로 운영 여부를 확인하세요. "
 "날씨 출처: \uf8ff Weather(Apple WeatherKit) — https://developer.apple.com/weatherkit/data-source-attribution/")

out={"deals":d['deals'],"lives":lives,"weekend":wk,"weekendNote":weekendNote,"weekendUpdatedAt":ISO}
json.dump(out, open('/workspace/subak-hotdeal/draft_part1.json','w'), ensure_ascii=False, indent=1)
print('deals',len(out['deals']),'lives',len(lives),'weekend',len(wk))
ids=[x['id'] for x in out['deals']]
print('deal id dup', len(ids)-len(set(ids)))
print('weekend ids', [x['id'] for x in wk])
