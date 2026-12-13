import json, copy, re, collections

P = '/workspace/subak-hotdeal/deals.json'
OUT = '/workspace/subak-hotdeal/work/draft_part1.json'
d = json.load(open(P))

NOW = '2026-12-14 07:10'
ISO = '2026-12-14T07:10:00+09:00'
WK_ISO = '2026-12-14T07:10:00+09:00'

deals = [copy.deepcopy(x) for x in d['deals']]
byid = {x['id']: x for x in deals}

# ---------- 1) sourceNote 정리: 오래된 재확인 문구 제거, 최신 확인 1줄만 유지 ----------
stamp_re = re.compile(r'^(?:\d{4}-\d{2}-\d{2}\s+|\d{1,2}/\d{1,2}\s+)?\d{1,2}:\d{2}\s*(?:재확인|확인)')
def trim(sn):
    parts = [p.strip() for p in (sn or '').split(' · ') if p.strip()]
    base, stamps = [], []
    for p in parts:
        if stamp_re.match(p) or '재확인(' in p or '확인 시도(' in p:
            stamps.append(p)
        else:
            base.append(p)
    keep = base[:]
    if stamps:
        keep.append(stamps[-1])
    return ' · '.join(keep)

before = sum(len(x.get('sourceNote') or '') for x in deals)
for x in deals:
    x['sourceNote'] = trim(x.get('sourceNote', ''))
after = sum(len(x.get('sourceNote') or '') for x in deals)
print('sourceNote chars', before, '->', after)

# ---------- 2) 오늘 확인분 (2026-12-13 23:08 구간, 비쿠팡 33건) ----------
# id, 할인율 정정(페이지 표기와 다를 때만), 확인 메모
checked = [
 ('new-20261208-6', None, '오늘의집: 25,900원·28% → 18,500원·무료배송(제주/도서 3,000원)·12/16(수) 이내 90% → 유지'),
 ('new-20261208-1', None, '오늘의집: 82,000원·27% → 59,800원·무료배송·12:00 결제 시 오늘 출발·12/16(수) 이내 93% → 유지'),
 ('new-20261206-01', None, '오늘의집: 49,900원·75% → 12,300원·특가·무료배송(제주/도서 1,000원)·11:00 결제 시 오늘 출발·12/17(목) 이내 82% → 유지'),
 ('new-20261205-04', None, 'G마켓: 79,900원·74% → 20,720원 쿠폰가·내일 12/15(화) 출발 예정 → 유지'),
 ('new-20261204-01', None, '오늘의집: 89,700원·24% → 67,500원·무료배송·17:00 결제 시 오늘 출발·12/16(수) 이내 90% → 유지'),
 ('new-20261203-07', None, '무신사: 115,000원·45% → 63,000원·후기 4.8(6)·키즈 세트 의류 1위 → 유지'),
 ('new-20261203-01', None, '오늘의집: 29,900원·54% → 13,500원·무료배송·12/16(수) 이내 93% → 유지'),
 ('new-20261207-1', 21, '오늘의집: 69,000원·21% → 53,900원·무료배송·14:00 결제 시 오늘 출발·12/16(수) 이내 91% → 유지(페이지 표기 21%)'),
 ('new-20261201-07', None, '무신사: 21,000원·39% → 12,900원·후기 5(20) → 유지'),
 ('new-20261201-08', None, '무신사: 21,000원·39% → 12,900원·후기 4.8(47)·최저가 도전 → 유지'),
 ('new-20261130-11', 32, '오늘의집: 42,900원·32% → 28,900원·무료배송·14:00 결제 시 오늘 출발·12/15(화) 이내 → 유지(페이지 표기 32%)'),
 ('new-20261208-5', 43, '오늘의집: 45,900원·43% → 25,900원·무료배송·12:00 결제 시 오늘 출발·12/16(수) 이내 94% → 유지(페이지 표기 43%)'),
 ('new-20261129-37', None, '카카오톡딜: 33,000원·14% → 28,500원~·재고 있음(InStock)·후기 4.0(28) → 유지'),
 ('new-20261129-32', None, 'G마켓: 14,500원·12% → 12,760원 쿠폰가·오늘출발(오전 11시 전 주문) → 유지'),
 ('new-20261129-30', None, '오늘의집: 68,000원·36% → 43,500원·무료배송·12:00 결제 시 오늘 출발·12/16(수) 이내 95% → 유지'),
 ('new-20261129-29', None, '오늘의집: 19,900원·40% → 11,900원·무료배송·12/16(수) 이내 84% → 유지'),
 ('new-20261129-25', None, '무신사: 239,000원·50% → 120,340원·결산 빅세일 → 유지'),
 ('new-20261129-19', None, '오늘의집: 49,000원·49% → 24,900원·무료배송·14:00 결제 시 오늘 출발·12/16(수) 이내 95% → 유지'),
 ('new-20261129-18', 24, '오늘의집: 109,000원·24% → 82,000원·특가·무료배송·12:00 결제 시 오늘 출발·12/16(수) 이내 93% → 유지(페이지 표기 24%)'),
 ('new-20261129-12', None, 'G마켓: 15,200원·15% → 12,920원 할인가·12/17(목) 출발 예정 → 유지'),
 ('ohou-new-10', 44, '오늘의집: 23,900원·44% → 13,230원·무료배송·12:00 결제 시 오늘 출발·12/16(수) 이내 93% → 유지(페이지 표기 44%)'),
 ('ohou-new-09', None, '오늘의집: 28,000원·39% → 17,000원·배송 3,000원(7만원↑ 무료)·14:00 결제 시 오늘 출발·12/16(수) 이내 88% → 유지'),
 ('new-20261201-14', None, 'G마켓: 26,500원·20% → 21,200원 쿠폰가·오늘출발(오후 3시 전) → 유지'),
 ('ohou-new-06', 7, '오늘의집: 12,800원·7% → 11,800원·무료배송(도서산간 3,000원)·12/17(목) 이내 99% → 유지(페이지 표기 7%)'),
 ('new-20261208-4', None, '무신사: 40,000원·47% → 21,330원·후기 4.9(67)·오늘 22시까지 결제 시 내일(화) 도착보장 → 유지'),
 ('new-20261209-2', None, '오늘의집: 25,000원·19% → 20,160원·무료배송·15:00 결제 시 오늘 출발·내일(화) 이내 도착 → 유지'),
 ('cm29-07', None, '29CM: 50,900원·16% → 42,900원·재고 있음(InStock) → 유지'),
 ('cm29-06', None, '29CM: 23,900원·17% → 19,800원·재고 있음(InStock) → 유지'),
 ('cm29-02', None, '29CM: 32,900원·18% → 26,900원·재고 있음(InStock) → 유지'),
 ('meokkaebi-06', None, '오늘의집: 22,200원·19% → 17,900원·무료배송·12:00 결제 시 오늘 출발·내일(화) 이내 도착 → 유지'),
 ('meokkaebi-05', 54, '오늘의집: 43,800원·54% → 19,900원·무료배송·12/17(목) 이내 99% → 유지(페이지 표기 54%)'),
 ('meokkaebi-03', None, '오늘의집: 25,700원·30% → 17,900원·무료배송·내일(화) 이내 도착 → 유지'),
]
assert len(checked) == 32, len(checked)
for i, disc, msg in checked:
    x = byid[i]
    assert x['checked'] == '2026-12-13 23:08', (i, x['checked'])
    x['checked'] = NOW
    if disc is not None and x.get('disc') != disc:
        x['disc'] = disc
    x['sourceNote'] = x['sourceNote'] + ' · ' + NOW + ' 재확인(' + msg + ')'

# ---------- 3) 29CM 엠엠즈 파자마 → 무신사 오르시떼 파자마로 교체 ----------
old = byid['new-20261202-08']
old_checked = old['checked']  # 2026-12-13 23:08, 페이지 판매가 29,900원(40%)로 인상 확인
new_deal = {
 "id": "new-20261214-1",
 "name": "오르시떼 아동 C810 미닝체크 긴소매 파자마 세트",
 "brand": "오르시떼",
 "price": 29910,
 "was": 60000,
 "disc": 50,
 "unitLabel": "",
 "unitValue": None,
 "unitBase": None,
 "unitWord": "",
 "badges": ["무료배송"],
 "condition": "50% 할인 · 무신사 회원 무료배송 · 후기 5(5.0) · 키즈 속옷/홈웨어 2위 · 12/16(수) 도착 99%",
 "source": "무신사",
 "sourceNote": "50% 할인(정가 60,000원 → 29,910원) · 후기 5(5.0) · 키즈 속옷/홈웨어 2위(2026.12.8 기준) · 무신사 회원 전품목 무료배송 · 12/16(수) 이내 도착 99% · " + NOW + " 무신사 상품 페이지 확인",
 "checked": NOW,
 "url": "https://www.musinsa.com/products/7466124",
 "refUrl": "",
 "note": "교체사유: 엠엠즈 로지 파자마(29CM)가 단품쿠폰 종료로 페이지 판매가 29,900원(40%)·첫 구매가 25,420원만 확인돼 종전 20,930원(58%)을 확인할 수 없어, 같은 키즈 잠옷 카테고리의 무신사 특가로 교체.",
 "ages": ["toddler", "kids"],
 "cat": "키즈",
 "emoji": "🧦",
 "image": "https://image.msscdn.net/thumbnails/images/goods_img/20261007/7466124/7466124_17913299294317_500.jpg?w=780",
 "addedAt": ISO,
}
idx = deals.index(old)
deals[idx] = new_deal
byid.pop('new-20261202-08')
byid['new-20261214-1'] = new_deal

# 정렬: addedAt 최신순(기존 파일 관례 확인 후 유지)
deals.sort(key=lambda x: (x.get('addedAt') or ''), reverse=True)
print('deals:', len(deals))
cats = collections.Counter(x['cat'] for x in deals)
print(cats)

# ---------- 4) lives ----------
lives = [copy.deepcopy(x) for x in d['lives']]
now_hm = '07:10'
lives = [x for x in lives if not (x['date'] < '2026-12-14' or (x['date'] == '2026-12-14' and x['time'] < now_hm))]
K = '카카오 쇼핑라이브'
N = '네이버 쇼핑라이브'
new_lives = [
 {"id":"lv-20261214-2010","date":"2026-12-14","time":"20:30","platform":K,
  "title":"사보텐 연말 홈파티 풍성한 홀리데이 LIVE","tag":"라이브 한정 3종 혜택!",
  "note":"사보텐 일본 정통 수제 등심 돈까스 15팩 외 골라담기 · 혜택가 공개 예정 · 12/14 07:05 카카오 캘린더 확인",
  "url":"https://shoppinglive.kakao.com/live/62339",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261124104746_53966f1daac840a1979c766f61b35591.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261214-2011","date":"2026-12-14","time":"20:30","platform":K,
  "title":"[아빠식당]SNS핫템 ! 강원 쫀득감자 단독혜택 !","tag":"최대 78% 할인+카쇼라 쿠폰",
  "note":"겉바속쫀 강원 쫀득감자 300g 3팩(+시즈닝 증정) · 혜택가 공개 예정 · 12/14 07:05 카카오 캘린더 확인",
  "url":"https://shoppinglive.kakao.com/live/62477",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261208151204_80ae7431b0354d53b264bd4768fff89c.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261219-2030","date":"2026-12-19","time":"20:30","platform":K,
  "title":"해운대 갈비탕 연말 특가! 워커힐 신상 파스타까지","tag":"할인쿠폰+구매 인증 이벤트",
  "note":"해운대암소갈비집 뼈없는 갈비탕 800g×4팩(총 3.2kg) · 워커힐 신상 파스타 · 혜택가 공개 예정 · 12/14 07:08 카카오 캘린더 확인",
  "url":"https://shoppinglive.kakao.com/live/62607",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261208152311_b4701661573b4249ab1016931c27e15e.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261219-2031","date":"2026-12-19","time":"20:30","platform":K,
  "title":"하리보 카카오 쇼핑라이브 젤리 쟁여두는 날!","tag":"머그컵/가방 선착순 증정!",
  "note":"[1+1] 하리보 대용량 버킷 골라담기 · 혜택가 공개 예정 · 12/14 07:08 카카오 캘린더 확인",
  "url":"https://shoppinglive.kakao.com/live/62774",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261207155433_f278fd5d787a44c28b146b23a203b9ac.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261219-2032","date":"2026-12-19","time":"20:30","platform":K,
  "title":"순수식품 유기농 레몬즙 100포 대용량~82%","tag":"배민 1만원권 5명 추첨",
  "note":"순수식품 착즙 100% 유기농 레몬즙 1박스(100포) 대용량 · 최대 82% · 혜택가 공개 예정 · 12/14 07:08 카카오 캘린더 확인",
  "url":"https://shoppinglive.kakao.com/live/62909",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20260929101226_16602d8845e84d999a5f8cb95fa8da42.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261220-1900","date":"2026-12-20","time":"19:00","platform":N,
  "title":"[네이버단독] 12/20(일) 해리포터x오설록 선런칭! 최대 40%_2차","tag":"네이버 단독 선런칭 · 최대 40%",
  "note":"[해리포터X오설록] 호그와트 티 베리에이션 기숙사 세트(티 베리에이션 30 + 담요 + 머그 + 텀블러) 122,000원 → 73,200원(40%) · 무료배송 · 11:00 1차 방송에 이은 2차 · 12/14 07:08 네이버 캘린더 확인",
  "url":"https://shoppinglive.naver.com/livebridge/2117948",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMDhfMSAg/MDAxNzk2NzAyNDUxNTc4.o-EugPSIgtSK6rCP7YGGrg1Jhf7QHtzA9PYvU4LFgiAg.NWLCrkYY9XR802bN0MUDF4sYdL-MCFwZS4hS5eUwT54g.JPEG/image.jpg?type=w600_q90"},
]
have_ids = {x['id'] for x in lives}
for n in new_lives:
    assert n['id'] not in have_ids, n['id']
lives.extend(new_lives)
lives.sort(key=lambda x: (x['date'], x['time']))
print('lives:', len(lives), collections.Counter(x['date'] for x in lives))

# ---------- 5) weekend ----------
wk = [copy.deepcopy(x) for x in d['weekend']]
drop = ['wk-08', 'wk-25', 'wk-29', 'wk-30', 'wk-32', 'wk-33', 'wk-37']
dropped = [x['title'] for x in wk if x['id'] in drop]
wk = [x for x in wk if x['id'] not in drop]
print('dropped', len(dropped), dropped)

wk_new = [
 {"id":"wk-39","title":"문화역서울284 《비밀의 성탄역 2026》 크리스마스 마켓",
  "place":"서울 중구 · 문화역서울284 본관·RTO(서울역 옛사옥)",
  "period":"2026.12.18 ~ 12.20","category":"팝업",
  "ages":["toddler","kids","family"],"fee":"무료",
  "weekendNote":"12/19(토) 본관 12:00~18:00·RTO 11:00~18:00, 12/20(일) 본관 12:00~17:00·RTO 11:00~17:00(종료 10분 전 입장 마감) · 입장료 무료 · 라이프스타일·식품·패션·공예·키즈 100여 개 브랜드 마켓, 어린이 합창단·재즈 라이브·DJ 파티·산타 퍼레이드·꼬마 엘프를 찾아라 · 만들기·그림책 프로그램은 사전예매 마감(마켓·공연·퍼레이드는 현장 관람) · 1·4호선 서울역 · 12/14 07:10 문화역서울284 공식 페이지 확인",
  "url":"https://www.seoul284.org/program/view/category/320/state/5/menu/332?idx=381",
  "image":"","checked":"2026-12-14 07:10"},
 {"id":"wk-40","title":"DDP 상생마켓: 크리스마스마켓",
  "place":"서울 중구 · 동대문디자인플라자(DDP) DDP마켓",
  "period":"2026.12.18 ~ 12.20 (12:00~20:00)","category":"팝업",
  "ages":["toddler","kids","family"],"fee":"무료",
  "weekendNote":"12/19(토)·20(일) 12:00~20:00 · 크리스마스 시즌 디자인 아이템·연말 선물·트리 장식·홈파티용품 셀러 30팀 · 별도 입장료 안내 없음(현장 구매) · 2·4·5호선 동대문역사문화공원역 · 12/14 07:10 서울시 펀서울 축제 페이지 확인",
  "url":"https://festival.seoul.go.kr/festival/main/festivalView.do?festacode=1001",
  "image":"","checked":"2026-12-14 07:10"},
 {"id":"wk-41","title":"2026 한강플플 크리스마스 캔디케인",
  "place":"서울 광진 · 뚝섬한강공원 한강플플",
  "period":"2026.12.18 ~ 12.27 (월요일 휴관)","category":"공원·자연",
  "ages":["toddler","kids","family"],"fee":"무료",
  "weekendNote":"12/19(토) 10:00~22:00, 12/20(일) 10:00~20:00 · 입장·포토존 무료 · 만들기 체험 12/19 크리스마스 무드등, 12/20 펠트 트리(12:00~18:40, 회차별 16명 현장 접수) · 캐럴 오픈마이크 14:00 · 산타 포토·캔디케인 찾기·팔로우 사탕 증정 · 7호선 자양(뚝섬한강공원)역 3번 출구 · 12/14 07:10 서울시 펀서울 축제 페이지 확인",
  "url":"https://festival.seoul.go.kr/festival/main/festivalView.do?festacode=994",
  "image":"","checked":"2026-12-14 07:10"},
 {"id":"wk-42","title":"남한산성역사문화관 '얼씨구 팥씨구 동지팥티'",
  "place":"경기 광주 · 남한산성역사문화관",
  "period":"2026.12.20(일) 10:00~17:00","category":"전시·체험",
  "ages":["toddler","kids","family"],"fee":"무료",
  "weekendNote":"사전예약 없이 현장 참여, 10가지 프로그램 모두 무료 · 가족 참여 공연 <징글벨을 울려라!> 11:00·14:00(강당) · 새해 달력 꾸미기·크리스마스 비즈 팔찌·연 만들기·딱지 접기(다목적홀 10:00~12:00·13:00~17:00) · 페이스페인팅·AI 포토존 · 동지팥죽·어묵·물떡 나눔 13:00~(설문 참여, 수량 소진 시 조기 종료) · 12/14 07:10 경기문화재단 행사 페이지 확인",
  "url":"https://ggcf.kr/events/344",
  "image":"","checked":"2026-12-14 07:10"},
 {"id":"wk-43","title":"국립과천과학관 「동지 팥티 @팥 터지는 달콤한 K-사이언스」",
  "place":"경기 과천 · 국립과천과학관 중앙홀 1·2층·천체투영관",
  "period":"2026.12.19(토) · 12.20(일) · 12.22(화)","category":"전시·체험",
  "ages":["toddler","kids","family"],"fee":"프로그램 무료 (과학관 입장료·주차 별도)",
  "weekendNote":"12/19·20·22 사흘간 · 천체사진 공모전 수상작 특별전 '코스모스 포커스'(중앙홀 2층, 상시) · 12/20 'TIME OUT! SHOW 동지책력: 2027년을 만나다'(천체투영관) · '동짓날, 그림자를 찾아서' 해시계 체험(완료 시 마우스패드 제작) · 과학관 황감제·청참 레코드(12/20·22, 중앙홀 1층) · 동지 붉은빛 SNS 챌린지 · 동원 양반죽 팥죽 2,000개 협찬 · 주차료·일부 프로그램 유료 · 4호선 대공원역 · 12/14 07:10 과기정통부 보도자료(12/11) 확인",
  "url":"https://www.msit.go.kr/bbs/view.do?bbsSeqNo=94&nttSeqNo=3188088&sCode=user",
  "image":"","checked":"2026-12-14 07:10"},
 {"id":"wk-44","title":"2026 전세대 희망나눔축제 — 문화예술 체험 & 희망나눔 콘서트",
  "place":"서울 동작 · 동작구청 신청사 지하 1층·4층 대강당",
  "period":"2026.12.19(토) 14:00~18:20","category":"전시·체험",
  "ages":["kids","family"],"fee":"무료 (입장 시 라면 또는 핫팩 1개 기부)",
  "weekendNote":"1부 문화예술 체험·세대공감 프로그램 14:00~17:00(지하 1층 체험존), 2부 콘서트 17:00~18:20(4층 대강당) · 입장료 대신 라면 1개 또는 핫팩 1개 기부 · 7호선 장승배기역 1번 출구 65m · 12/14 07:10 서울시 펀서울 축제 페이지 확인",
  "url":"https://festival.seoul.go.kr/festival/main/festivalView.do?festacode=996",
  "image":"","checked":"2026-12-14 07:10"},
]
wk.extend(wk_new)
print('weekend:', len(wk))

weekendNote = (
 "2026-12-14 07:10 기준 · 이번 주는 평일 비 소식이 많고 주말은 토요일이 맑게 갠 흐림, 일요일은 이슬비가 있습니다. "
 "수원 영통구 예보(Apple WeatherKit)는 12/18(금) 부분흐림 -2~2도·강수 0%, 12/19(토) 흐림 -4~2도·강수 0%(밤 12%), "
 "12/20(일) 이슬비 -2~4도·강수확률 69%(낮 56%·밤 57%)이고, 12/16(수)~17(목)은 비 75~93%, 12/21(월)은 이슬비 74%에 낮 눈발 47%입니다. "
 "서울 도심도 12/19(토) -4~2도·강수 0%, 12/20(일) -3~5도·이슬비 57%(낮 45%)로 같습니다. "
 "해는 12/19 07:41에 뜨고 17:16에 지므로 야외 코스는 16시 30분 전에 마무리하세요. "
 "미세먼지는 경기남부 김량장동 관측(12/14 06:00) PM10 2·PM2.5 4로 '좋음'이고, 주말 예보는 아직 제공되지 않습니다(AirKorea). "
 "**이번 주말(12/19~20) 추천** — 토요일은 비 걱정 없이 실내·실외 모두 가능: ① 문화역서울284 《비밀의 성탄역 2026》(12/19 12:00~18:00, 무료, 100여 개 브랜드 마켓·산타 퍼레이드·재즈 라이브) "
 "② DDP 상생마켓 크리스마스마켓(12:00~20:00, 무료) ③ 한강플플 크리스마스 캔디케인(10:00~22:00, 입장·포토존 무료, 12:00~18:40 무드등 만들기 현장 접수) "
 "④ 국립과천과학관 '동지 팥티'(천체사진전·해시계 체험, 프로그램 무료) ⑤ 서울어린이대공원 산타마을 프리마켓(11:00~16:00·마술 14:00, 공원 무료). "
 "일요일은 오후 이슬비 확률이 있어 ⑥ 남한산성역사문화관 '얼씨구 팥씨구 동지팥티'(10:00~17:00, 무료, 공연·만들기·팥죽 나눔)나 "
 "⑦ 경기도어린이박물관 12월 무료운영일(12/19·20, 예약 필요·1회차 10:00~13:30·2회차 14:00~17:30)처럼 실내 위주로 잡는 편이 좋습니다. "
 "12/13(일)로 끝난 7건(서울식물원 겨울축제 '헤세의 정원', 예술로 탐험대 성과전, 물재생 즐겨찾기, 전국민 AI 페스티벌, 국토발전전시관 ROOM7, 남산골 야간 방탈출, 서강도서관 해봄공간 오픈데이)은 목록에서 뺐습니다. "
 "12/20(일) 서울식물원 야간개장은 12.24~27에 다시 열리고, 12/27까지 이어지는 행사(더현대 크리스마스 빌리지·롯데타운 크리스마스 마켓·스타필드 고양 별빛 소원숲·안산 빛의 나라·광화문 마켓·서울어린이대공원 산타마을 등)는 그대로 두었습니다. "
 "기간·요금·운영시간은 주최 측 사정으로 바뀔 수 있으니 방문 전 공식 페이지를 확인하세요."
)

out = {
 "updatedAt": ISO,
 "note": d["note"],
 "deals": deals,
 "lives": lives,
 "weekend": wk,
 "weekendNote": weekendNote,
 "weekendUpdatedAt": WK_ISO,
}
json.dump(out, open(OUT,'w'), ensure_ascii=False, indent=1)
print('saved', OUT)
print('lives per date', collections.Counter(x['date'] for x in out['lives']))
