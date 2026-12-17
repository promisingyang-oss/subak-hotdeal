import json, copy, re, datetime

KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
SHORT = now.strftime('%m/%d %H:%M')
WMARK = now.strftime('%m/%d %H:%M')
UPD = now.replace(second=0, microsecond=0).isoformat()

SRC = '/workspace/subak-hotdeal/deals.json'
OUT = '/workspace/subak-hotdeal/work/draft_part1.json'
W = '/workspace/subak-hotdeal/work/20261218-0700'

d = json.load(open(SRC, encoding='utf-8'))
oh1 = json.load(open(W + '/verify_ohou_2112.json', encoding='utf-8'))
oh2 = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ohou = {**oh1, **oh2}

def won(n): return f'{int(n):,}원'

deals = copy.deepcopy(d['deals'])
target_groups = {'2026-12-17 21:12', '2026-12-17 22:08'}

# G마켓 확인값 (브라우저 화면: item.gmarket.co.kr/Item?goodscode=4885480024)
GM = {
 'new-20261217-b29': 'G마켓 20,400원 쿠폰가·기존가 27,900원(26%) 유지·무료배송(CJ택배)·12/22(화) 출발 예정·12/23(수)까지 도착 99%·상품평 2(4.0)·구매하기 활성(품절 아님)·2개 이상 구매 시 개당 500원 할인·"가격인하" 표시',
}

cond_fix = {
 'new-20261217-b7': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-b8': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-b11': ('12/23(수) 이내 도착', '12/24(목) 이내 도착'),
 'new-20261217-b14': ('12/23(수) 이내 도착', '12/24(목) 이내 도착'),
 'new-20261217-b15': ('내일(금) 이내 도착', '12/21(월) 이내 도착'),
 'new-20261217-b16': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-b18': ('내일(금) 이내 도착', '12/21(월) 이내 도착'),
 'new-20261217-b19': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-b25': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-b26': ('12/21(월) 이내 도착', '12/22(화) 이내 도착'),
 'new-20261217-b30': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-b31': ('내일(금) 이내 도착', '12/21(월) 이내 도착'),
 'new-20261217-b34': ('12/21(월) 이내 도착', '12/22(화) 이내 도착'),
 'new-20261217-b39': ('12/23(수) 이내 도착', '12/24(목) 이내 도착'),
 'new-20261217-b40': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-a17': ('주문제작(1/11 이내 도착)', '주문제작(1/12(화) 이내 도착)'),
 'new-20261217-a18': ('12/22(화) 이내 도착', '12/23(수) 이내 도착'),
 'new-20261217-a24': ('12/21 이내 도착', '12/22(화) 이내 도착'),
 'new-20261217-b29': ('12/22(화)까지 도착 99%', '12/22(화) 출발 예정 · 12/23(수)까지 도착 99%'),
}

cutoff = {  # 오늘의집 오늘출발 마감시각
 'new-20261217-a13':'15:00','new-20261217-a14':'14:00','new-20261217-a15':'14:00','new-20261217-a16':'14:00',
 'new-20261217-a25':'14:00','new-20261217-a28':'14:00','new-20261217-b9':'15:00','new-20261217-b10':'15:00',
 'new-20261217-b13':'15:00','new-20261217-b20':'12:00','new-20261217-b21':'12:00','new-20261217-b22':'14:00',
 'new-20261217-b32':'12:00','new-20261217-b33':'12:00','new-20261217-b41':'12:00','new-20261217-b42':'12:00',
 'new-20261217-b43':'12:00',
}

upd = 0
for x in deals:
    if x.get('checked') not in target_groups:
        continue
    sid = x['id']
    if x['source'] == '오늘의집':
        r = ohou[sid]
        price = int(r['price']); reg = int(r['reg'])
        assert price == x['price'], (sid, price, x['price'])
        assert reg == (x['was'] if x['was'] is not None else price), (sid, reg, x['was'])
        assert r['sold'] == 'false' and r['buy'] == 'true', (sid, r)
        disc = x.get('disc')
        note = f'오늘의집 {won(price)}'
        if reg and reg > price:
            note += f'·정가 {won(reg)}({disc}%)'
        note += ' 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)'
        rev = r.get('rev')
        if rev not in (None, '0'):
            note += f'·리뷰 {rev}'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + note + ') → 유지'
        if sid in cutoff:
            old = '오늘출발 마감(내일 출발)'
            assert old in x['condition'], (sid, x['condition'])
            x['condition'] = x['condition'].replace(old, f'{cutoff[sid]}까지 결제 시 오늘 출발')
    elif x['source'] == 'G마켓':
        note = GM[sid]
        x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + note + ') → 유지'
    else:
        raise SystemExit('unexpected source ' + x['source'])
    if sid in cond_fix:
        old, new = cond_fix[sid]
        assert old in x['condition'], (sid, old, x['condition'])
        x['condition'] = x['condition'].replace(old, new, 1)
    x['checked'] = STAMP
    upd += 1
print('deals updated', upd, 'at', STAMP)
cnt_target = sum(1 for x in deals if x.get('checked') == STAMP)
assert cnt_target == 50, cnt_target

# ---------- lives ----------
lives = copy.deepcopy(d['lives'])
now_hm = now.strftime('%H:%M')
past = [l for l in lives if l['date'] < now.strftime('%Y-%m-%d') or (l['date'] == now.strftime('%Y-%m-%d') and l['time'] <= now_hm)]
assert not past, past
new_live = {
 "id": "lv-20261225-2128764",
 "date": "2026-12-25",
 "time": "10:00",
 "platform": "네이버 쇼핑라이브",
 "title": "겨울 신상 칸쵸호빵",
 "tag": "",
 "note": "네이버Show핑라이브 · [12입] 칸쵸호빵 4입(단팥·야채·초코) 16,900원 → 12,900원(23%) · 겨울간식 기획전 22종 · 혜택플러스(12/25 23:59까지) · " + now.strftime('%m/%d %H:%M') + " 네이버 캘린더 확인",
 "url": "https://shoppinglive.naver.com/livebridge/2128764",
 "image": "https://g-selected.pstatic.net/MjAyNjEyMTFfMjYw/MDAxNzk2OTcyNjY5MDgz.wdOr_HZZ4WjRqdlOTPw8Z-bLVVjH_Z3cpxd8Oh1KJO4g.EYWAuIZRcX5gBdvQ-tjn1ycdLYC0NU36Rt7sSjdk8Mgg.PNG/image.png?type=w600_q90",
}
assert not any(x['url'] == new_live['url'] for x in lives)
lives.append(new_live)

# ---------- weekend ----------
wk = copy.deepcopy(d['weekend'])
byid = {x['id']: x for x in wk}
def touch(i, extra):
    x = byid[i]
    x['checked'] = STAMP
    x['weekendNote'] = x['weekendNote'].rstrip() + ' · ' + extra

touch('wk-18', '12/18 07:12 재확인(국립과천과학관 첨단기술관 12.7~12.21 재정비 휴관·12.22 정식 개관, 12월 휴관일은 월요일뿐이라 이번 주말 12/19(토)·12/20(일) 정상 개관, 상설전시관·유아체험관 운영)')
touch('wk-36', '12/18 07:12 서울시립과학관 공식 체험이벤트 페이지 재확인(교육기간 2026-12-06~12-27, 12/20(일) 13:00~17:00, 무료·예약 불필요·현장 참여 유지)')
touch('wk-43', '12/18 07:12 재확인: 12/19(토)·20(일)·22(화) 사흘간, 21(월)은 정기휴관 · 12/20 14:00 천체투영관 TIME OUT! SHOW 「동지책력: 2027년을 만나다」는 사전예약·유료(5,000원, 7세 이상)이고 해시계 체험·황감제·청참 레코드·SNS 챌린지·천체사진전은 현장 참여 무료 · 12/19 19:00~20:30 연말 돔 콘서트(천체투영관, 현장참여)도 같은 날 열림')
touch('wk-13', '12/18 07:12 경기도어린이박물관 공지 재확인(12월 무료운영일 12/19(토)·12/20(일) 유지, 1회차 10:00~13:30·2회차 14:00~17:30, 입장 인원 80% 온라인 사전예매·20% 현장 발권, 12/12~15 각 회차 조기 마감 가능)')

wk.append({
 "id": "wk-49",
 "title": "봄ON한강 — 2026 겨울 한강페스티벌 (전통 단청 포토돔·휴식돔·K-디저트 마켓)",
 "place": "서울 영등포 · 여의도한강공원 이벤트 광장 일대(5호선 여의나루역)",
 "period": "2026.12.19(토) ~ 12.27(일) (매일 13:00~20:00)",
 "weekendNote": "무료 · 예약 없음(현장 참여) · 지름 15m·높이 6m 돔 2개(단청·꽃신 트리 꾸민 포토돔, 평상·소반 놓인 휴식돔) · K-디저트 팝업 8곳(과일 찹쌀떡·피자 설기·단호박 인절미 등 떡 디저트·전통 음료) · 과일 찹쌀떡 만들기(SNS 게시물 업로드 후 참여, 하루 100명 선착순)와 떡메치기 체험은 12/19(토)·12/20(일)·12/25~27 15:00~17:00 운영 · 12/24(목) 18:00부터 포토돔 꽃눈 연출 · 어린이는 보호자 동반(돔 안 음식물 반입 불가, 간식은 휴식돔에서) · 우천(시간당 5mm 이상)·한파·대설 특보 시 취소될 수 있음 · 문의 070-4705-8860 · 12/18 07:12 서울시 한강공원 공식 행사 페이지·펀서울에서 기간·시간·프로그램 확인",
 "category": "겨울축제",
 "ages": ["toddler", "kids", "family"],
 "fee": "무료 (체험 프로그램은 현장 선착순)",
 "url": "https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=496&mid=538",
 "image": "https://www.seoul.go.kr/festa/hangang/files/2026/12/6b10ff9ba7b195.36263940-1024x614.png",
 "checked": STAMP,
})

wk.append({
 "id": "wk-50",
 "title": "서울라이트 DDP 2026 겨울 'K-Iconic Light' — 카카오프렌즈·해치 미디어파사드",
 "place": "서울 중구 · 동대문디자인플라자(DDP) 전면부·어울림광장 일대(2·4·5호선 동대문역사문화공원역)",
 "period": "2026.12.17(목) ~ 12.31(목) (일~목 18:00~22:00 / 금·토·12.24~25 18:00~23:00)",
 "weekendNote": "무료 · 예약 없음(야외 관람) · 222m DDP 외벽 미디어파사드가 30분 간격 반복 상영(모스그래픽 'Open the Box', 카카오프렌즈 'FRIENDS UNIVERSE: Finding Stars', 오요우 '빛나는 모든 계절', 성립 'Between the Lines', 해치&소울프렌즈 'Seoulful Winter') · 카카오프렌즈·해치&소울프렌즈 포토존·포토부스·한파쉼터 운영 · 이번 주말 12/19(토)·12/20(일)은 18:00~23:00(토)·~22:00(일) 상영 · 12/24~25 크리스마스 스페셜 '라춘복즈 퍼포먼스' 추가 상영, 12/31 23:00~2027.1.1 01:00 '2027 First Light' 카운트다운·불꽃쇼 · 기상·현장 상황에 따라 변경될 수 있음 · 12/18 07:12 서울시 펀서울·서울시 미디어허브 보도자료(12/15)로 기간·시간 확인",
 "category": "팝업",
 "ages": ["toddler", "kids", "family"],
 "fee": "무료",
 "url": "https://festival.seoul.go.kr/festival/main/festivalView.do?festacode=452",
 "image": "https://mediahub.seoul.go.kr/uploads/mediahub/2026/12/xhUedpkVRXdUOviwNOHMEiIQuXYcrAcb.jpg?ver=1.0",
 "checked": STAMP,
})

# ---------- weekendNote ----------
weekend_note = (
 f"{now.strftime('%Y-%m-%d %H:%M')} 기준 · 이번 주말(12/19~20)은 토·일 모두 흐리고 눈·비 예보가 없습니다(강수확률 0%). "
 "수원 예보(Apple WeatherKit)는 12/19(토) 흐림 -5~0도·강수확률 0%, 12/20(일) 대체로 흐림 -6~3도·강수확률 0%이고, "
 "12/18(금)은 대체로 흐림 -2~4도·0%, 서울은 12/19 -5~1도·12/20 -6~2도로 역시 강수 0%입니다. "
 "해는 12/19 07:41에 떠 17:16에 지고(12/20은 07:41·17:17 · 서울 12/19 17:16·12/20 17:16) 야외 코스는 16시 30분 전에 마무리하세요. "
 "아침 최저 -5~-6도로 매운 추위라 오전보다 낮 12~15시가 좋고, 바람은 토 12km/h·일 6km/h로 일요일이 덜 춥습니다. "
 "미세먼지는 수원 광교동(12/18 05:00) PM10 44·PM2.5 28, 수원 신풍동(12/18 06:00) PM10 45·PM2.5 28, 서울 용산구(06:00) PM10 41·PM2.5 28로 모두 '보통'이고, 경기도 남부는 12/19(토) '좋음' 예보입니다. "
 "눈·비가 없어 야외 코스도 가능하지만 아침 -6~-5도라 12시 이후에 나서고, 해 지기 전(16:30)까지 마치는 일정으로 잡으세요. 스케이트장·미디어파사드 같은 야외는 낮·초저녁에, 실내는 오전이나 해 진 뒤에 두면 좋습니다. "
 "오늘 12/18(금)에는 서울광장 스케이트장이 개장(개장일 무료)하고, 봄ON한강(여의도)·문화역서울284 '비밀의 성탄역'·DDP 상생마켓이 문을 엽니다. "
 "지난 일정 정리: 이번 주말(12/19~20)에 이미 끝난 일정은 없습니다(wk-11 서울식물원 야간개장은 12.24~27, wk-28 용산 아틀리에·wk-38 용인 상상의숲은 12.20까지로 이번 주말 포함). "
 "(출처: Apple Weather · AirKorea)"
)

img_filled = 0
for lst in (lives, wk):
    for x in lst:
        if not x.get('image'):
            pass

out = {
 "updatedAt": UPD,
 "note": d['note'],
 "deals": deals,
 "lives": lives,
 "weekend": wk,
 "weekendNote": weekend_note,
 "weekendUpdatedAt": UPD,
 "summary": {
   "deals": {"total": len(deals), "verified": upd, "groups": ["2026-12-17 21:12 (25건: 오늘의집 24·G마켓 1)", "2026-12-17 22:08 (25건: 오늘의집 25)"],
             "replaced": 0, "priceChange": 0, "soldOut": 0,
             "conditionFixes": len(cond_fix),
             "coupang": "대표 2건(6904721397·6146829266) web_fetch 403 crawl_http_403 → 차단 지속, 중단(쿠팡 항목 0건)",
             "expired72h": 0},
   "lives": {"total": len(lives), "added": 1, "removed": 0,
             "naver": "12/18~12/25 캘린더 열림(dc:6 키즈·dc:2 푸드 대조, 신규는 39건 중 12/25 10:00 칸쵸호빵 1건 — 나머지는 성인 건기식·생수 등 제외)",
             "kakao": "12/18~12/26 조회, 12/25는 0건(미오픈/예정 없음), 12/26 7건은 1주일 범위(12/18~25) 밖이라 보류 · 신규 0건(대부분 성인 건기식·뷰티·여행·생활)",
             "earliest": "12/18 08:30 카카오(이미 시작된 방송 없음)"},
   "weekend": {"total": len(wk), "added": 2, "removed": 0, "rechecked": 4, "recheckedIds": ["wk-18","wk-36","wk-43","wk-13"]},
   "imagesFilled": img_filled,
 },
 "sourcesNotes": "SOURCES.md 기록용 근거 메모는 work/20261218-0700/sources_notes.md 참조",
}

json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', OUT, 'UPD', UPD)
print('deals', len(out['deals']), 'lives', len(out['lives']), 'weekend', len(out['weekend']))
bad = [x['id'] for x in out['deals'] if x['checked'] > STAMP]
print('future checked:', bad)
print('dup live urls:', len(lives) - len({x['url'] for x in lives}))
print('dup weekend ids:', len(wk) - len({x['id'] for x in wk}))
