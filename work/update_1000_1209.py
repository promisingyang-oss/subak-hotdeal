import json, shutil

shutil.copy('deals.json', 'work/deals.backup.1000_1209.json')
shutil.copy('SOURCES.md', 'work/SOURCES.backup.1000_1209.md')

T = '2026-12-09 10:15'
P = 'deals.json'
d = json.load(open(P, encoding='utf-8'))
by = {x['id']: x for x in d['deals']}

notes = {
 'ggomayongpum-02': '10:15 재확인(쿠팡 m.검색 경유 확인: 41,900원·28% → 29,990원·1개당 234원·무료배송·평점 5(9,683)·내일(목) 12/10 도착 → 유지)',
 'new-20261202-07': '10:15 재확인(16,900원·33% → 11,300원·평점 5(649)·와우 무료배송·내일(목) 12/10 도착 → 유지)',
 'new-20261202-05': '10:15 재확인(35,800원·44% → 19,900원·1매당 14원·무료배송·평점 5(766)·내일(목) 도착 → 유지)',
 'new-20261202-02': '10:15 재확인(35,000원·26% → 25,900원·무료배송·평점 5(1,469)·내일(목) 도착 → 유지)',
 'new-20261130-15': '10:15 재확인(13,000원·31% → 8,900원·10g당 742원·평점 4.5(1,982)·내일(목) 도착 → 유지)',
 'new-20261129-25': '10:15 재확인(무신사 페이지: 239,000원·49% → 121,470원·결산 빅세일·2,500원 적립 → 유지)',
 'new-20261203-05': '10:15 재확인(무신사 페이지: 79,000원·55% → 35,700원·후기 4(평점 5) → 유지)',
 'new-20261129-20': '10:15 재확인(27,900원·21% → 21,900원·무료배송·12:00 결제 시 오늘 출발·12/11 88% → 유지)',
 'new-20261129-19': '10:15 재확인(49,000원·49% → 24,900원·무료배송·14:00 결제 시 오늘 출발·12/11 93% → 유지)',
 'new-20261129-18': '10:15 재확인(109,000원·24% → 82,000원·특가·무료배송·리뷰 5,086·12/11 93% → 유지)',
 'new-20261129-06': '10:15 재확인(6,500원·20% → 5,200원·배송 3,000원(3만원↑ 무료)·12/11 99% → 유지)',
 'new-20261129-05': '10:15 재확인(125,000원·12% → 108,900원·무료배송·내일(목) 도착 → 유지)',
 'new-20261206-01': '10:15 재확인(49,900원·75% → 12,300원·특가·무료배송·12/14 81% → 유지)',
 'new-20261205-04': '10:15 재확인(G마켓: 79,900원·74% → 20,720원 쿠폰가·무료배송(한진)·내일 12/10 출발·12/11 93% → 유지)',
 'new-20261207-1': '10:15 재확인(69,000원·21% → 53,900원·무료배송·12/11 91% → 유지)',
 'new-20261208-5': '10:15 재확인(45,900원·43% → 25,900원·무료배송·12/11 94% → 유지)',
 'new-20261204-02': '10:15 재확인(15,000원·27% → 10,900원·무료배송·내일(목) 도착 → 유지)',
 'new-20261208-4': '10:15 재확인(무신사: 40,000원·47% → 21,330원·후기 67(4.9)·22시까지 결제 시 내일(목) 도착보장 → 유지)',
 'new-20261208-6': '10:15 재확인(25,900원·42% → 14,900원·무료배송·12/11 90% → 유지)',
 'ohou-new-13': '10:15 재확인(16,200원·19% → 13,000원·무료배송·12/15 92% → 유지)',
 'ohou-new-12': '10:15 재확인(16,500원·27% → 11,900원·배송 3,500원 선결제·12/11 99% → 유지)',
 'ohou-new-10': '10:15 재확인(23,900원·44% → 13,230원·무료배송·리뷰 587·12/11 93% → 유지)',
 'ohou-new-09': '10:15 재확인(28,000원·39% → 17,000원·배송 3,000원(7만원↑ 무료)·12/11 88% → 유지)',
 'ohou-new-07': '10:15 재확인(79,200원·57% → 33,900원·특가·무료배송·리뷰 289(4.9)·12/11 94% → 유지)',
 'ohou-new-06': '10:15 재확인(12,800원·7% → 11,800원·무료배송·12/14 99% → 유지)',
}
for i, note in notes.items():
    x = by[i]
    if x['checked'] < T:
        x['checked'] = T
    x['sourceNote'] = (x['sourceNote'] + ' · 2026-12-09 ' + note) if x['sourceNote'] else '2026-12-09 ' + note

# ---- 조건 문자열: 날짜 경과 반영 ----
by['ggomayongpum-02']['condition'] = '무료배송 · 대형(L) 128매(1매당 234원) · 내일(목) 12/10 도착'
by['new-20261202-07']['condition'] = '정가 16,900원 · 내일(목) 12/10 도착 · 와우 무료배송'
by['new-20261202-05']['condition'] = '무료배송 · 70매 20팩(1,400매) · 내일(목) 12/10 도착 · 상품평 766'
by['new-20261202-02']['condition'] = '무료배송 · 화이트 1개 · 내일(목) 12/10 도착 · 상품평 1,469'
by['new-20261130-15']['condition'] = '120g(4봉) 1세트 · 내일(목) 12/10 도착 · 상품평 1,982'
by['ohou-new-13']['condition'] = '무료배송 · 900g 2개 · 12/15(화) 이내 도착 92%'
by['new-20261208-6']['condition'] = '무료배송 · 1.5L 12pet · 12/11(금) 이내 도착 90%'
by['ohou-new-09']['condition'] = '배송비 3,000원 · 70,000원 이상 구매 시 무료 · 12/11(금) 이내 도착 88%'
by['ohou-new-10']['condition'] = '무료배송 · 12/11(금) 이내 도착 93% · 리뷰 587'
by['ohou-new-07']['condition'] = '특가 · 무료배송 · 190ml 48팩 · 12/11(금) 이내 도착 94%'

# 그 밖의 오래된 날짜 표기 일괄 정리
for x in d['deals']:
    if '내일(수) 12/9' in x['condition']:
        x['condition'] = x['condition'].replace('내일(수) 12/9', '내일(목) 12/10')

# ---- 라이브: 10:00 시작 방송 제거 ----
started = {'lv-20261209-100', 'lv-20261209-103', 'lv-20261209-107',
           'lv-20261209-109', 'lv-20261209-91', 'lv-20261209-104'}
before = len(d['lives'])
d['lives'] = [x for x in d['lives'] if x['id'] not in started]
removed = before - len(d['lives'])

# ---- 라이브 보충 ----
new_lives = [
 {
  'id': 'lv-20261215-110', 'date': '2026-12-15', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] BERRY X-MAS FINAL SALE🎅',
  'tag': '홀리데이+세일',
  'note': '베리클로젯 · 콤비 폴라 티셔츠 1+1 39,700원 → 27,800원(29%) · 배송비 3,000원',
  'url': 'https://shoppinglive.naver.com/livebridge/2088583',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDhfMjI2/MDAxNzk2NzAxNjAwMTIy.c1Lq_bOzxKK_kNXIFv_fIxIhfMqt0g1awl3ux-FbfX8g.rAG4LwoT-tr1cByMMjmrUOZwqfMmnVcdWbr3OoDYgB4g.JPEG/image.jpg?type=w600_q90'
 },
 {
  'id': 'lv-20261215-111', 'date': '2026-12-15', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '🎄🧸 차앤맘 아기 보습템 홀리데이+세일 LIVE',
  'tag': '네쇼라 연말특가 · 알림받기 쿠폰',
  'note': '차앤맘 · 패밀리 보습 듀오 세트 88,000원 · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2090158',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDFfMTI4/MDAxNzk2MDgxODY4NDk1.7lADPYHI86nWni3cklsZlR31otKZ2i-sWN3JZiAdLSQg.iuExbSM3ebLn5ff7k6m3uVq0L6vz9W6pW2IaBr2x84Qg.JPEG/image.jpg?type=w600_q90'
 },
 {
  'id': 'lv-20261215-112', 'date': '2026-12-15', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] 에이블코지샤인 휴대용유모차 라이브',
  'tag': '라이브 알림받기 쿠폰',
  'note': '씨투엠뉴 · 트라이크 유모차 620,000원 → 528,000원(14%) · 전용 악세사리 135,000원 → 20,000원(85%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2124550',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDhfMjY4/MDAxNzk2NzAzMjU5Njc1.x_8C0aUs_s5cc9XVoB_KAxMgjkanl8cqCwcJ-F2NJYsg.bkesKFJFKlcX7Yl4ihHbOCoJgXyfqJB03T4lDmSkflAg.JPEG/image.jpg?type=w600_q90'
 },
 {
  'id': 'lv-20261212-203', 'date': '2026-12-12', 'time': '20:30', 'platform': '카카오 쇼핑라이브',
  'title': '갈비양념 칼집 돼지 목살구이 600g+600g 만원대',
  'tag': '주문인증 10명 추첨',
  'note': '청년상점 · 39,900원 → 15,900원(60%) · 무료배송 · 라이브 상품 12/11 17시부터 판매',
  'url': 'https://shoppinglive.kakao.com/live/62470',
  'image': 'https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261126172236_2b6f9c11114f455495a4b16c202131bf.png?type=thumb&opt=R1080x1080'
 },
]
existing_ids = {x['id'] for x in d['lives']}
added = 0
for nl in new_lives:
    if nl['id'] not in existing_ids:
        d['lives'].append(nl)
        added += 1

d['updatedAt'] = '2026-12-09T10:15:00+09:00'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

ids = [x['id'] for x in d['deals']]
print('deals', len(ids), 'dup', len(ids) - len(set(ids)))
print('lives removed', removed, 'added', added, 'total', len(d['lives']))
print('checked >= T:', sum(1 for x in d['deals'] if x['checked'] >= T))
