import json, os
from datetime import datetime, timedelta, timezone
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

now = datetime.now(timezone(timedelta(hours=9)))
STAMP = now.strftime('%Y-%m-%d %H:%M')
ISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('STAMP', STAMP, 'ISO', ISO)

d = json.load(open('deals.json'))

notes = {
 'new-20261208-1': '오늘의집: 82,000원·27% → 59,800원·무료배송·리뷰 446·12/14(월) 출발·12/15(화) 93% → 유지',
 'new-20261204-01': '오늘의집: 89,700원·24% → 67,500원·무료배송·리뷰 3·17:00 결제 시 오늘 출발·12/15(화) 90% → 유지',
 'new-20261202-08': '29CM: 49,800원·58% → 20,930원·배송 3,000원(6만원↑ 무료)·리뷰 1 → 유지',
 'new-20261129-37': '카카오톡딜: 33,000원·13% → 28,500원·무료배송·리뷰 27·누적구매 819·평균 2일 이내 100% → 유지',
 'new-20261129-30': '오늘의집: 68,000원·36% → 43,500원·무료배송·리뷰 1,208·12/14(월) 출발·12/15(화) 95% → 유지',
 'new-20261201-10': '오늘의집: 45,000원·46% → 23,900원·무료배송·12/15(화) 이내 도착 → 유지(도착 표기 12/14→12/15)',
 'new-20261129-20': '오늘의집: 27,900원·21% → 21,900원·무료배송·제주 배송 불가·12/15(화) 88% → 유지',
 'new-20261129-18': '오늘의집: 109,000원·24% → 82,000원·무료배송·리뷰 5,109·12/14(월) 출발·12/15(화) 93% → 유지',
 'new-20261201-19': 'G마켓: 25,800원·5% → 24,510원 쿠폰가·무료배송(CJ) → 유지',
 'new-20261129-06': '오늘의집: 6,500원·20% → 5,200원·배송 3,000원(3만원↑ 무료)·12/14(월) 출발·12/15(화) 99% → 유지',
 'new-20261129-05': '오늘의집: 125,000원·12% → 108,900원·무료배송·12/14(월) 출발·12/15(화) 이내 도착 → 유지',
 'ohou-new-13': '오늘의집: 16,200원·19% → 13,000원·무료배송·리뷰 16·12/17(목) 92% → 유지',
 'ohou-new-12': '오늘의집: 16,500원·27% → 11,900원·배송 3,500원 선결제·12/15(화) 99% → 유지',
 'new-20261201-20': 'G마켓: 17,600원·20% → 14,080원·배송 3,000원(3만원↑ 무료, CJ)·12/14(월) 출발 예정 → 유지',
 'ohou-new-10': '오늘의집: 23,900원·44% → 13,230원·무료배송·리뷰 588·12/14(월) 출발·12/15(화) 93% → 유지',
 'ohou-new-09': '오늘의집: 28,000원·39% → 17,000원·배송 3,000원(7만원↑ 무료)·제주/도서산간 배송 불가·12/14(월) 출발·12/15(화) 88% → 유지(오늘 출발 문구 사라짐)',
 'new-20261201-14': 'G마켓: 26,500원·20% → 21,200원 쿠폰가·무료배송(한진)·오늘출발 마감(내일 출발 예정) → 유지',
 'ohou-new-07': '오늘의집: 79,200원·57% → 33,900원·특가·무료배송·12/14(월) 출발·12/15(화) 94% → 유지',
 'ohou-new-06': '오늘의집: 12,800원·7% → 11,800원·무료배송·리뷰 19·제주 배송 불가·12/16(수) 99% → 유지',
 'ohou-new-05': '오늘의집: 98,000원·35% → 63,000원·무료배송·리뷰 1,717·12/14(월) 출발·12/15(화) 94% → 유지',
 'ohou-new-04': '오늘의집: 77,960원·52% → 36,700원·무료배송·리뷰 20,244·12/14(월) 출발·12/15(화) 92% → 유지',
 'new-20261208-4': '무신사: 40,000원·47% → 21,330원·후기 67(4.9)·오늘 22시까지 결제 시 내일(토) 도착보장 → 유지',
 'cm29-10': '29CM: 23,800원·할인 표기 없음·배송비 2,500원(3만원↑ 무료)·리뷰 115 → 유지',
 'cm29-06': '29CM: 23,900원·17% → 19,800원·배송 3,000원(7만원↑ 무료)·리뷰 216 → 유지',
 'cm29-02': '29CM: 32,900원·18% → 26,900원·배송 3,000원(7만원↑ 무료)·리뷰 14 → 유지',
 'meokkaebi-05': '오늘의집: 43,800원·54% → 19,900원·무료배송·12/16(수) 99% → 유지',
 'meokkaebi-03': '오늘의집: 25,700원·30% → 17,900원·무료배송·12/14(월) 이내 도착 → 유지',
 'meokkaebi-02': '오늘의집: 27,900원·30% → 19,390원·무료배송·리뷰 322·12/16(수) 92% → 유지',
 'meokkaebi-01': '오늘의집: 41,160원·37% → 25,900원·무료배송·리뷰 157·12/14(월) 출발·12/15(화) 94% → 유지',
 'new-20261201-01': 'G마켓: 20,900원·14% → 17,900원·무료배송(롯데)·오늘출발·12/14(월) 출발 예정·12/15(화) 89% → 유지',
 'new-20261201-09': '오늘의집: 32,900원·49% → 16,490원·무료배송·12/15(화) 이내 도착 → 유지',
 'new-20261207-03': '무신사: 29,900원·72% → 8,420원 쿠폰적용가·후기 4(5.0) → 유지',
 'new-20261203-05': '무신사: 79,000원·55% → 35,700원·후기 5(5.0) → 유지',
 'new-20261205-02': '오늘의집: 34,900원·53% → 16,400원·특가·무료배송·리뷰 174·12/14(월) 출발·12/15(화) 99% → 유지',
 'new-20261205-03': '오늘의집: 29,900원·62% → 11,200원·특가·무료배송·리뷰 5,560·제주 배송 불가·12/15(화) 96% → 유지',
}

conds = {
 'new-20261201-10': '무료배송 · 극세사 잠옷 세트 · 12/15(화) 이내 도착',
 'ohou-new-09': '배송비 3,000원 · 70,000원 이상 구매 시 무료 · 제주/도서산간 배송 불가 · 12/14(월) 출발 · 12/15(화) 이내 도착 88%',
 'new-20261201-14': '쿠폰가 · 무료배송(한진) · 오늘출발 마감(내일 출발 예정)',
 'meokkaebi-03': '무료배송 · 30g 6봉 · 12/14(월) 이내 도착',
}

m = {x['id']: x for x in d['deals']}
missing = [k for k in notes if k not in m]
assert not missing, missing
for k, n in notes.items():
    x = m[k]
    x['sourceNote'] = (x['sourceNote'] + ' · ' + STAMP + ' 재확인(' + n + ')').strip()
    x['checked'] = STAMP
for k, c in conds.items():
    m[k]['condition'] = c

# --- lives: remove started (none before 15:0x today), add new upcoming ---
lives = d['lives']
D13A_IMG = 'https://g-selected.pstatic.net/MjAyNjExMDlfMjQg/MDAxNzk0MTkwNDMzOTYz.NyE1bJpF2EyEnzhJfIrO9LPf69uygHOeZJeXAI-dxzkg.GZ2VPH3fD3ZzATFBYNgoaAMzSNViT9NdgJWaQUMlb9og.JPEG/image.jpg?type=w600_q90'
D13B_IMG = 'https://g-selected.pstatic.net/MjAyNjEyMDNfNDcg/MDAxNzk2MjgxMTAxNTEw.L7CIewXyXaCa5E28W1hcuy_PSD2k_ajwJUQB4BCyVi4g.ytmgjPrv805rt6UvrDdCl-WyDy6W-5-ZH9SCyYqRgoog.PNG/image.png?type=w600_q90'
P = 'https://phinf.pstatic.net/dthumb/?src=%22'

new_lives = [
 {"id":"lv-20261213-201","date":"2026-12-13","time":"10:30","platform":"네이버 쇼핑라이브",
  "title":"[뉴발란스키즈] 12월 BRAND DAY LIVE✨",
  "tag":"알림받기 쿠폰 · 라이브 소개 상품 5%+5%",
  "note":"뉴발란스 키즈 공식몰 · 덤블 자켓 129,000원 외 글로시 숏다운 239,000~259,000원 · 무료배송 · 인형 키링 10명·5천원 쇼핑지원금 15명씩 2회 추첨",
  "url":"https://shoppinglive.naver.com/livebridge/2092076","image":D13A_IMG},
 {"id":"lv-20261213-202","date":"2026-12-13","time":"14:30","platform":"네이버 쇼핑라이브",
  "title":"[뉴발란스키즈] 12월 베스트셀러쇼 LIVE🏆",
  "tag":"알림받기 쿠폰 · 라이브 소개 상품 5%+5%",
  "note":"뉴발란스 키즈 공식몰 · NBgC 글로시 롱다운(구스) 329,000원 · 포켓 포인트 미디다운(구스) 299,000원 · 무료배송 · 양키링 15명씩 2회 추첨",
  "url":"https://shoppinglive.naver.com/livebridge/2098297","image":D13B_IMG},
 {"id":"lv-20261217-214","date":"2026-12-17","time":"10:00","platform":"네이버 쇼핑라이브",
  "title":"🎄홀리데이 특집 : 매일 고단백 루틴 + 추가증정 혜택",
  "tag":"홀리데이 특집 · 추가 증정",
  "note":"매일두유 99.9 플레인 저당두유 190ml 24팩 31,200원 → 17,900원(42%) · 무료배송(새벽배송) · 매일유업 직영스토어",
  "url":"https://shoppinglive.naver.com/livebridge/2116613","image":P+"https%3A%2F%2Fshop-phinf.pstatic.net%2F20261209_4%2F1796796848528NP6YN_JPEG%2F53212077662305421_188041127.jpg%22&service=selective&type=f240_240_q90"},
 {"id":"lv-20261217-215","date":"2026-12-17","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍]🔥마장동 투뿔한우🔥연말특가 최대 77% 파격세일✨",
  "tag":"구매인증 이벤트 · 소통왕 이벤트",
  "note":"1등급 마장동 투뿔 한우 선물 세트(평점 4.93) 598,000원 → 139,900원(76%) · 무료배송 · 화려한우",
  "url":"https://shoppinglive.naver.com/livebridge/2090570","image":P+"https%3A%2F%2Fshop-phinf.pstatic.net%2F20260709_228%2F1783556268957Y5pSU_PNG%2F56376323025083534_1606183846.png%22&service=selective&type=f240_240_q90"},
 {"id":"lv-20261217-216","date":"2026-12-17","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"크리스마스엔 래핑카우로🎄 10% 할인쿠폰 + 키링 증정",
  "tag":"구매금액별 사은품 · 퀴즈 이벤트",
  "note":"래핑카우 벨큐브 24큐브 4종혼합 + 고메스타일 44,720원 → 38,900원(13%) · 배송비 2,000원 · 아기치즈 핑거푸드",
  "url":"https://shoppinglive.naver.com/livebridge/2095707","image":P+"https%3A%2F%2Fshop-phinf.pstatic.net%2F20260819_49%2F1787124943721J2OCL_JPEG%2F57651798521574661_730424659.jpg%22&service=selective&type=f240_240_q90"},
 {"id":"lv-20261217-217","date":"2026-12-17","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍] 두드림 아이클타임 x 홀리몰리 세일💖",
  "tag":"성장기 어린이 영양",
  "note":"아이클타임 키성장 FGO 30포 + 츄어블 칼슘·마그네슘·비타민D3 K2 30포 세트 300,000원 → 169,000원(43%) · 무료배송 · 두드림공식스토어",
  "url":"https://shoppinglive.naver.com/livebridge/2098996","image":P+"https%3A%2F%2Fshop-phinf.pstatic.net%2F20261118_186%2F1794979192590MmU2r_JPEG%2F41612993868846574_754751415.jpg%22&service=selective&type=f240_240_q90"},
 {"id":"lv-20261217-218","date":"2026-12-17","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"60분 핫딜 잘 먹는 사람들은 온더고 직장인 점심 필수템 라이브",
  "tag":"60분 핫딜",
  "note":"아워홈 온더고 냉동 도시락 8팩 골라담기(미니 치즈함박스테이크 정식 290g 외 25종) 55,840원 → 37,840원(32%) · 무료배송",
  "url":"https://shoppinglive.naver.com/livebridge/2116483","image":P+"https%3A%2F%2Fshop-phinf.pstatic.net%2F20261104_39%2F1793804324828Tmop2_JPEG%2F9706048791668977_1437458419.jpg%22&service=selective&type=f240_240_q90"},
 {"id":"lv-20261217-219","date":"2026-12-17","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"신성한쇼핑LIVE X 정다연떡 최대할인 최초 라이브",
  "tag":"구매인증 이벤트",
  "note":"정다연 프리미엄 찹쌀떡 4가지맛 선물세트 42,000원 · 무료배송 · 성탄절 특별 할인(12/14~12/25)",
  "url":"https://shoppinglive.naver.com/livebridge/2118004","image":P+"https%3A%2F%2Fshop-phinf.pstatic.net%2F20260418_195%2F1776476880573CbmE9_JPEG%2F110609714042480050_1098987058.jpg%22&service=selective&type=f240_240_q90"},
 {"id":"lv-20261217-213","date":"2026-12-17","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"🏆유팡 연말감사제 — ~18만원 할인 + 4종 사은품 + 100% 페이백",
  "tag":"구매인증 이벤트 · 100% 페이백",
  "note":"유팡 시그니처2 플러스 젖병소독기(트레이 3종) 532,000원 → 407,000원(23%) · 무료배송 · 맘편한 육아",
  "url":"https://shoppinglive.naver.com/livebridge/2109538","image":P+"https%3A%2F%2Fshop-phinf.pstatic.net%2F20261130_45%2F1796023045526lrVDa_JPEG%2F59012114654336166_188686880.jpg%22&service=selective&type=f240_240_q90"},
]

existing = {x['id'] for x in lives}
for L in new_lives:
    assert L['id'] not in existing, L['id']
    assert set(L) == {'id','date','time','platform','title','tag','note','url','image'}, set(L)
lives.extend(new_lives)
# keep date+time order stable
lives.sort(key=lambda x: (x['date'], x['time']))

d['updatedAt'] = ISO
assert len(d['deals']) == 100
ids = [x['id'] for x in d['deals']]
assert len(ids) == len(set(ids))
lids = [x['id'] for x in lives]
assert len(lids) == len(set(lids))

json.dump(d, open('deals.json','w'), ensure_ascii=False, separators=(',',':'))
print('deals', len(d['deals']), 'lives', len(lives))
import collections
print(collections.Counter(x['date'] for x in lives))
