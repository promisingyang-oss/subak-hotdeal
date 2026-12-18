import json, copy, re, datetime

KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
SHORT = now.strftime('%m/%d %H:%M')
UPD = now.replace(second=0, microsecond=0).isoformat()

SRC = '/workspace/subak-hotdeal/deals.json'
OUT = '/workspace/subak-hotdeal/work/draft_part1.json'
W = '/workspace/subak-hotdeal/work/20261219-0700'

d = json.load(open(SRC, encoding='utf-8'))
ohou = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {x['id']: x for x in json.load(open(W + '/verify29.json', encoding='utf-8'))}


def won(n):
    return f'{int(n):,}원'


deals = copy.deepcopy(d['deals'])
target_groups = {'2026-12-18 21:10', '2026-12-18 22:10'}

# G마켓 확인값 (web_fetch: item.gmarket.co.kr/Item?goodscode=...)
GM = {
    'new-20261218-4': ('G마켓 20,930원 쿠폰가·기존가 93,000원(77%) 유지·페이퍼플레인키즈·무료배송 한진택배'
                       '·오늘출발 주말·공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 94%·제주/도서 3,000원'
                       '·어린이제품 안전인증·품절 표기 없음'),
    'new-20261218-5': ('G마켓 13,430원 쿠폰가·기존가 59,600원(77%) 유지·페이퍼플레인키즈·무료배송 한진택배'
                       '·오늘출발 주말·공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 94%(직전 93%에서 소폭 상승)·제주/도서 3,000원'
                       '·어린이제품 안전인증·품절 표기 없음'),
    'new-20261218-6': ('G마켓 42,830원 쿠폰가·기존가 61,000원(29%) 유지·롯데백화점·블랙야크키즈 폴라 ABKSHW4907(180~240mm)'
                       '·무료배송·12/22(화) 출발 예정(직전 12/21 → 하루 밀림)·12/23(수)까지 도착 99%'
                       '·품절 표기 없음'),
    'new-20261217-c1': ('G마켓 9,300원 쿠폰가·기존가 41,300원(77%) 유지·페이퍼플레인키즈·무료배송 한진택배'
                        '·오늘출발 주말·공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 94%·제주/도서 3,000원'
                        '·어린이제품 공급자적합성확인·품절 표기 없음'),
}

cond_fix = {
    'new-20261218-5': ('12/22(화) 도착 93%', '12/22(화) 도착 94%'),
    'new-20261218-6': ('12/21(월) 출발 예정 · 12/22(화) 도착 99%', '12/22(화) 출발 예정 · 12/23(수) 도착 99%'),
}

upd = 0
for x in deals:
    if x.get('checked') not in target_groups:
        continue
    sid = x['id']
    if x['source'] == '오늘의집':
        r = ohou[sid]
        assert str(r['status']) == '200', (sid, r)
        price = int(r['price']); reg = int(r['reg'])
        assert price == x['price'], (sid, price, x['price'])
        assert reg == (x['was'] if x['was'] is not None else price), (sid, reg, x['was'])
        assert r['sold'] == 'false' and r['buy'] == 'true', (sid, r)
        disc = x.get('disc')
        if reg and reg > price and disc:
            assert abs((reg - price) / reg * 100 - disc) < 1.0, (sid, disc, (reg - price) / reg * 100)
        note = f'오늘의집 {won(price)}'
        if reg and reg > price:
            note += f'·정가 {won(reg)}({disc}%)'
        note += ' 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)'
        rev = r.get('rev')
        if rev not in (None, '0'):
            note += f'·리뷰 {rev}'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + note + ') → 유지'
    elif x['source'] == 'G마켓':
        assert sid in GM, sid
        x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + SHORT + ' 재확인(' + GM[sid] + ') → 유지'
    elif x['source'] == '29CM':
        v = v29[sid]
        assert v.get('imp'), (sid, v)
        raw = int(re.sub(r'[^\d]', '', v['price_raw']))
        strike = int(re.sub(r'[^\d]', '', v['strike'][0]))
        assert raw == x['price'], (sid, raw, x['price'])
        assert strike == x['was'], (sid, strike, x['was'])
        disc = x['disc']
        assert abs((strike - raw) / strike * 100 - disc) < 1.0, (sid, disc)
        if sid == 'new-20261217-a5':
            assert v['soldout'] is True
            assert '52332138' in v['soldout_ctx'][0] and '52332150' in v['soldout_ctx'][1]
            a5h = open(W + '/pages/new-20261217-a5.html', encoding='utf-8').read()
            assert '[사이즈]90' in a5h and '[사이즈]150' in a5h
            note = (f'29CM 화면 표시가 {format(raw, ",")}원·정가 {format(strike, ",")}원({disc}%) 유지'
                    '·일부 사이즈 일시품절(90·150), 100~140 판매중·상품 판매중')
        else:
            assert v['soldout'] is False, (sid, v['soldout_ctx'])
            note = (f'29CM 화면 표시가 {format(raw, ",")}원·정가 {format(strike, ",")}원({disc}%) 유지'
                    '·품절 표기 없음')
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
assert upd == 51, upd
cnt_target = sum(1 for x in deals if x.get('checked') == STAMP)
assert cnt_target == 51, cnt_target

# ---------- lives ----------
lives = copy.deepcopy(d['lives'])
now_hm = now.strftime('%H:%M')
today = now.strftime('%Y-%m-%d')
past = [l for l in lives if l['date'] < today or (l['date'] == today and l['time'] <= now_hm)]
assert not past, past
assert not any(x['url'] == y['url'] for i, x in enumerate(lives) for y in lives[i + 1:])
# 신규 없음(아래 검증: 네이버 신규 42건·카카오 신규 72건 모두 육아·키즈·식료품/간식 대상 아님)

# ---------- weekend ----------
wk = copy.deepcopy(d['weekend'])
byid = {x['id']: x for x in wk}


def touch(i, extra):
    x = byid[i]
    x['checked'] = STAMP
    x['weekendNote'] = x['weekendNote'].rstrip() + ' · ' + extra


touch('wk-09', f'{SHORT} 서울시 공공서비스예약 페이지 재확인(12/19(토) 10:00~11:00 회차 유지·접수 마감 12/18 16:00으로 예약 마감(Booking Closed), 현장 참여 안내 없음)')
touch('wk-28', f'{SHORT} 재확인: 2026.12.11~12.20 13:00~19:00 유지, 12/19(토)·12/20(일)이 마지막 주말·입장 무료(실내)·사전예약 프로그램은 마감, 현장 상시체험만 운영')
touch('wk-34', f'{SHORT} 서울시설공단 서울어린이대공원 행사일정 재확인(12/19(토)·12/20(일) 11:00~16:00 후문 일대 산타마을 프리마켓·버스킹·소품 클래스 — 토 14:00 마술사 김정호·14:45 파티스트릿, 일 14:00 마술사 한성일·14:45 폴라로이드, 소품 클래스 3,000원 사전예약·잔여분 현장 접수)')
touch('wk-38', f'{SHORT} 재확인: 2026.12.11~12.20 10:00~17:00(12.14 휴관), 12/19(토)·12/20(일)이 마지막 주말·관람·체험 무료(작품 구매만 유료)·같은 장소 뮤지컬 <매직컬 스크루지>는 별도 유료(15,000원·용인시민 13,000원)')
touch('wk-39', f'{SHORT} 문화역서울284 공식 페이지 재확인(12/19(토) 본관 12:00~18:00·RTO 11:00~18:00, 12/20(일) 본관 12:00~17:00·RTO 11:00~17:00, 종료 10분 전 입장 마감·무료 유지·12/19 13:00 크리스마스 재즈 라이브·16:00 산타 퍼레이드·사전예매 프로그램은 마감)')
touch('wk-40', f'{SHORT} SEOUL 펀서울·DDP 공식 일정 재확인(2026.12.18~12.20 12:00~20:00, DDP마켓, 입장 무료 유지·12/19(토)·12/20(일)이 마지막 주말)')
touch('wk-42', f'{SHORT} 경기문화재단 행사 페이지(ggcf.kr/events/344) 재확인: 12/20(일) 10:00~17:00 유지·전 프로그램 무료·현장 참여(동지팥죽 나눔 13:00~17:00, 설문 참여·소진 시 마감, 다목적홀 체험 12:00~13:00 휴식)')
touch('wk-44', f'{SHORT} 펀서울·주최 측 안내 재확인: 12/19(토) 1부 체험 14:00~17:00(지하 1층 체험존)·2부 콘서트 17:00~18:20(4층 대강당) 유지·무료(라면 1개 또는 핫팩 1개 기부)·안내 표기마다 체험 시작 14시/15시 차이 있어 본문 기준 14:00')
touch('wk-45', f'{SHORT} 남산골한옥마을·펀서울 재확인: 12/19(토) 세시체험(팥난로·팥복 거북이 키링·동지 부적) 11:00~16:00 무료·동지책력 나눔 12:00~13:00·동지팥죽 15:00~16:00·한옥콘서트 <제비씨의 크리스마스> 14:00~14:40 5,000원(6세 이상, 당일 13:00부터 안내소 판매) 유지')

wk.append({
    "id": "wk-51",
    "title": "제5회 제물포웨이브 마켓 — 크리스마스 & 디저트 마켓",
    "place": "인천 제물포구 · 상상플랫폼 웨이브홀(월미로 33, 1호선·수인분당선 인천역 1번 출구 도보 3분)",
    "period": "2026.12.19(토) ~ 12.20(일) (11:00~18:00)",
    "weekendNote": "입장 무료·별도 신청 없음(현장 참여) · 로컬 베이커리·디저트·소품 셀러 60팀 · 대형 크리스마스 트리·포토존 · 체험 클래스(눈사람·트리 케이크 만들기, 크리스마스 쿠키 꾸미기, 캔들 만들기, 양말목 리스, 생화 스와그, 한지공예 — 비용·접수 방법은 현장 안내, 문의 010-9265-3796) · 크리스마스 게임 4종 무료 · 릴레이 타임특가 매일 13:00·16:30 · 무료 주차·반려견 동반 가능 · 실내라 한파 걱정 없음 · 같은 기간 개항장 일대 '제물포 타임로드 팝업하우스' 연계(네이버에서 '제물포타임로드 팝업하우스' 검색해 사전예약) · 같은 상상플랫폼 1·2관·라운지에서 오슬로우 빈티지 크리스마스 마켓(12/18~20 11:00~19:00, 성인 10,000원·초등학생 이하 무료)도 열림 · 12/19 07시 인천시 보도자료(12/13)·인천투어(한국관광공사) 확인 · 공식 인스타그램 @jemulpowav_official",
    "category": "팝업",
    "ages": ["infant", "toddler", "kids", "family"],
    "fee": "무료 (디저트·체험 클래스 비용 별도)",
    "url": "https://itour.incheon.go.kr/ssst/ssst/detail.do?cotId=APD24061910001290339",
    "image": "https://www.incheon.go.kr/comm/getImage?srvcId=ReportData&upperNo=jpg&fileNo=FILE_202612130825332250",
    "checked": STAMP,
})

wk.append({
    "id": "wk-52",
    "title": "2026 크리스마스트리 문화축제 — 연수구청 한마음광장 트리·포토존",
    "place": "인천 연수구 · 연수구청 한마음광장(원인재로 115, 수인분당선 원인재역)",
    "period": "2026.11.26(목) ~ 2027.1.15(금) (매일 17:00~22:00 점등)",
    "weekendNote": "무료·예약 없음 · 한마음광장 크리스마스트리·포토존 전시, 조명은 매일 17:00~22:00 점등 · 11.26 17:30 점등식(연수구청 송죽원·한마음광장) · 송도 제2청사(연구단지로 14, 송도한마당)에서도 11.25 점등식과 함께 2027.1.15까지 트리·경관조명 전시 · 현장 상황에 따라 일정이 바뀔 수 있음 · 문의 연수문화재단 032-822-1000 · 12/19 07시 연수문화재단 공식 페이지·송도라이프(12/18 갱신)에서 기간·점등 시간 확인",
    "category": "겨울축제",
    "ages": ["infant", "toddler", "kids", "family"],
    "fee": "무료",
    "url": "https://www.ysfac.or.kr/user/cultural/events_view.php?sq=417",
    "image": "https://www.ysfac.or.kr/upfiles/editor/2026_11/9a937022a92e802a1.jpg",
    "checked": STAMP,
})

wk.append({
    "id": "wk-53",
    "title": "현대프리미엄아울렛 송도점 크리스마스 'Christmas in NYC' — 13m 보랏빛 트리·고양이 스탬프 투어",
    "place": "인천 연수구 · 현대프리미엄아울렛 송도점(송도국제대로 123, 인천1호선 테크노파크역 도보 3분)",
    "period": "2026.11.7(토) ~ 12.31(목) (매일 10:30~21:00)",
    "weekendNote": "입장 무료·예약 없음(실내) · 1층 h'123 앞 13m 보랏빛 대형 트리, 뉴욕 거리 포토존 6곳(34th Fifth Avenue 트리 숍·42nd Broadway 호두까기 인형·85th Yorkville 뉴스스탠드 등), 3층 대형 고양이·모카버스 포토존(아이 눈높이) · 고양이 스탬프 투어(2층 보난자커피 앞 가판대에서 신문 받아 층별 도장 10곳 → 1층 사은데스크에서 스티커 교환) · 주말 한정 'CATS WANTED' 뉴욕 고양이 캐릭터가 12/27까지 매주 토·일 13·14·15·16·17시(각 30분) 등장(인증샷 SNS 업로드 추첨, 12/25까지 응모) · 수유실·기저귀교환대·유모차 대여 · 주말·공휴일 주차는 구매 금액에 따라 무료 시간 적용 · 문의 032-727-2233 · 12/19 07시 송도스토리(12/4)·맘맘·인천진에서 기간·시간·프로그램 확인",
    "category": "팝업",
    "ages": ["infant", "toddler", "kids", "family"],
    "fee": "무료",
    "url": "https://mom-mom.net/travel/places/6afbbff8951a48172d82ba1c",
    "image": "https://image.mom-mom.net/eyJidWNrZXQiOiJtb21tb20tbW9tc3RvdWNoIiwia2V5IjoicGxhY2VzLzZhZmJiZmY0MTNhYjFlNjk0OTQ1NjAxZi5qcGciLCJlZGl0cyI6eyJyZXNpemUiOnsid2lkdGgiOjEwODB9fX0=",
    "checked": STAMP,
})

wk.append({
    "id": "wk-54",
    "title": "경기북부어린이박물관 재개관 기념 크리스마스 특별행사 '크리스마스가 자라는 숲'",
    "place": "경기 동두천 · 경기북부어린이박물관 1층 로비·강당(평화로 2910번길 46)",
    "period": "2026.12.19(토) ~ 12.27(일)",
    "weekendNote": "행사 무료 · 두 달 공사 후 12/16 재개관 · 12/19(토) 14:00 마술·버블쇼, 16:00 캐럴·애니메이션 노래 공연(1층 강당) · '산타의 작은 작업실' 만들기 3종은 12/19(토)·12/26(토) 11:00~16:00 1층 로비에서 현장 접수(무료) · 크리스마스 우체국은 토·일 운영(카드 1장 1,000원) · 상설·기획전시는 100% 사전 예매로 현장 판매 없음, 관람일 당일까지 인터넷 예매·아기까지 인원수대로 예매 · 로비 행사만 볼 때도 예매가 필요한지 안내에 없어 방문 전 전화(031-868-9610) 확인 권장 · 12/19 07시 경기문화재단·박물관 공식 행사 페이지(events/142)·포스터 확인",
    "category": "전시·체험",
    "ages": ["infant", "toddler", "kids", "family"],
    "fee": "무료 (전시 관람료는 사전예매 화면에서 확인)",
    "url": "https://ngcm.ggcf.kr/events/142",
    "image": "https://ngcm.ggcf.kr/storage/upload/2026/12/15/f9a1HiVbIawgVvuqo7PxzIm6Xm7HVH0Jr38hATrA.jpg",
    "checked": STAMP,
})

wk.append({
    "id": "wk-55",
    "title": "성남시 야외 스케이트장(탄천) & 얼음썰매장(성남종합운동장) — 회당 1,000원",
    "place": "경기 성남 · 분당구 야탑동 탄천변 스케이트장 / 중원구 성남종합운동장 야외주차장 썰매장",
    "period": "2026.12.19(토) ~ 2027.2.14(일) (주말·공휴일 10:00~20:00, 회당 1시간)",
    "weekendNote": "회당 1,000원(스케이트·썰매·안전모 등 장비 대여 포함) · 12/19(토) 개장: 스케이트장 10:00 개장식 후 2~7회차 운영, 썰매장 13:00 개장식 후 운영 · 만 36개월 미만 이용 불가 · 스케이트장 4,000㎡(일반 링크 58×16m·민속썰매 링크 38×16m), 썰매장 8레인(폭 20m·길이 55m) 아이스 튜브 슬라이드 · 회차당 스케이트 130명·썰매 140명 중 각 90명은 인터넷 사전예매(이용 전날까지), 나머지 현장 선착순 · 주차 성남종합운동장(입장권 구매 시 4시간 무료) · 양호실·매점·푸드트럭·화장실 있음 · 문의 031-739-6749 · 12/19 07시 성남시 스케이트장·썰매장 공식 홈페이지와 뉴스1·뉴시스(12/14) 보도 확인",
    "category": "겨울축제",
    "ages": ["toddler", "kids", "family"],
    "fee": "회당 1,000원 (장비 대여 포함)",
    "url": "https://seongnam-winter.imweb.me/20",
    "image": "https://cdn.imweb.me/thumbnail/20261127/c4ba0f852f446.jpg",
    "checked": STAMP,
})

wk.append({
    "id": "wk-56",
    "title": "2026 수원 베이비페어 + 유아교육전",
    "place": "경기 수원 영통구 · 수원컨벤션센터 전시홀A(광교중앙로 140, 신분당선 광교중앙역 4번 출구 도보 10분)",
    "period": "2026.12.17(목) ~ 12.20(일) (10:00~17:30 · 주말 18:00까지)",
    "weekendNote": "입장 무료(사전등록 무료입장) · 임신·출산·육아용품(임부복·수유용품·유모차·카시트·유아식기·영유아 도서 등) 전시·판매 · 선착순 상품권 증정·임신축하 사은품·발육기 전용 상품권 할인 등 현장 이벤트 · 주최·주관 ㈜메세코리아, 문의 051-714-2306 · 12/19(토)·12/20(일)이 마지막 주말 · 12/19 07시 수원컨벤션센터 공식 행사 페이지·포스터와 mice365(12/16 확인)에서 기간·시간·요금 확인",
    "category": "전시·체험",
    "ages": ["infant", "toddler", "family"],
    "fee": "무료 (사전등록)",
    "url": "https://www.scc.or.kr/scc_event/2026-%ec%88%98%ec%9b%90-%eb%b2%a0%ec%9d%b4%eb%b9%84%ed%8e%98%ec%96%b4%ec%9c%a0%ec%95%84%ea%b5%90%ec%9c%a1%ec%a0%84-2/",
    "image": "https://www.scc.or.kr/wp-content/uploads/2026/11/%ED%8F%AC%EC%8A%A4%ED%84%B0.jpg",
    "checked": STAMP,
})

wk.append({
    "id": "wk-57",
    "title": "서울함공원 겨울 특별전시 '얼음왕국으로의 초대'",
    "place": "서울 마포 · 망원한강공원 서울함공원(마포나루길 407)",
    "period": "2026.11.14(토) ~ 2027.1.31(일) (10:00~18:00 · 입장 17:30까지, 매주 월요일·1.1 휴관)",
    "weekendNote": "서울함공원 입장료 성인 3,000원·청소년·군인 2,000원·어린이 1,000원 · 현장 참여·예약 없음 · 얼음왕국의 성문·거리와 궁전 전시, 왕좌 포토존(왕관·망토 착용 사진), 눈꽃 엽서에 새해 소원 적어 소원 트리에 달기, 키즈 놀이터 · 철제 함정 내부라 어린이는 보호자와 손잡고 관람 · 우천에도 운영 · 문의 서울함공원 안내센터 02-332-7500 · 12/19 07시 서울시 한강공원 공식 행사 페이지(evntSn=492)·2026 겨울 한강페스티벌 안내로 기간·시간·요금 확인",
    "category": "전시·체험",
    "ages": ["toddler", "kids", "family"],
    "fee": "성인 3,000원 / 청소년·군인 2,000원 / 어린이 1,000원",
    "url": "https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=492&mid=538",
    "image": "https://www.seoul.go.kr/festa/hangang/files/2026/11/6aff9fbeefbf13.91849271-1024x614.png",
    "checked": STAMP,
})

assert len({x['id'] for x in wk}) == len(wk), 'dup weekend ids'
assert len({x['url'] for x in wk}) == len(wk), 'dup weekend urls'

# ---------- weekendNote ----------
weekend_note = (
    f"{now.strftime('%Y-%m-%d %H:%M')} 기준 · 이번 주말(12/19~20)은 토·일 모두 대체로 흐리고 눈·비 예보가 없습니다(강수확률 0%). "
    "수원 영통구 예보(Apple WeatherKit)는 12/19(토) 대체로 흐림 -5~1도·강수확률 0%(바람 11km/h), 12/20(일) 대체로 흐림 -6~1도·강수확률 0%(바람 6km/h)이고, "
    "서울은 12/19 -5~1도·12/20 -7~1도, 인천은 12/19 -4~2도·12/20 -6~2도로 모두 강수 0%입니다. "
    "해는 수원 12/19 07:40에 떠 17:16에 지고(12/20은 07:41·17:17 · 서울 12/19 07:41·17:16, 인천 12/19 07:43·17:18) 야외 코스는 16시 30분 전에 마무리하세요. "
    "아침 최저 -5~-6도로 매운 추위라 오전보다 낮 12~15시가 좋고, 바람은 토 11km/h·일 6km/h로 일요일이 덜 춥습니다. "
    "미세먼지는 수원 영통구 광교동(12/19 06:00) PM10 18·PM2.5 4, 수원 팔달구 신풍동(06:00) PM10 16·PM2.5 6, 서울 용산구(06:00) PM10 19·PM2.5 12, 인천 신흥(06:00) PM10 13·PM2.5 8로 모두 '좋음'입니다. "
    "눈·비가 없고 대기질도 좋아 야외 코스도 가능하지만 아침 -5~-6도라 12시 이후에 나서고, 해 지기 전(16:30)까지 마치는 일정으로 잡으세요. 스케이트장·미디어파사드 같은 야외는 낮·초저녁에, 실내는 오전이나 해 진 뒤에 두면 좋습니다. "
    "12/19(토) 오늘 문을 여는 곳: 봄ON한강(여의도 13:00~20:00)·서울라이트 DDP(18:00~23:00)·한강플플 크리스마스 캔디케인(10:00~22:00)·서울광장 스케이트장(10:00~), 인천 제5회 제물포웨이브 마켓(상상플랫폼 11:00~18:00)·연수구청 한마음광장 트리(17:00 점등)·송도 현대아울렛 'Christmas in NYC', "
    "경기북부어린이박물관 재개관 크리스마스 행사(동두천)·성남 얼음썰매장(13:00 개장)·수원 베이비페어(마지막 주말), 서울어린이대공원 산타마을 프리마켓(11:00~16:00)·남산골 동지(11:00~16:00)·남산골 한옥콘서트(14:00)·동작 희망나눔축제(14:00~18:20)·과천과학관 동지 팥티·서울시립과학관 둘째 날 행사는 12/19(토)~20(일)에 이어집니다(12/20(일)에는 남한산성역사문화관 동지팥티 10:00~17:00, 서울시립과학관 '일상실험실' 13:00~17:00, 경기도어린이박물관 무료운영일). "
    "지난 일정 정리: 이번 주말(12/19~20)에 이미 끝난 일정은 없습니다(12/19 하루 일정인 서울숲 '정원이 즐겁다'는 오전 10시 회차·예약 마감, 남산골 동지·동작 희망나눔축제는 오늘 운영, wk-28 용산 아틀리에·wk-38 용인 상상의숲·wk-39 문화역서울284·wk-40 DDP 상생마켓은 12.20까지로 이번 주말 포함). "
    "(출처: Apple Weather · AirKorea)"
)

out = {
    "updatedAt": UPD,
    "note": d['note'],
    "deals": deals,
    "lives": lives,
    "weekend": wk,
    "weekendNote": weekend_note,
    "weekendUpdatedAt": UPD,
    "summary": {
        "deals": {
            "total": len(deals),
            "verified": upd,
            "groups": ["2026-12-18 21:10 (25건: 오늘의집 11·G마켓 4·29CM 10)", "2026-12-18 22:10 (26건: 오늘의집 26)"],
            "replaced": 0, "priceChange": 0, "soldOut": 0,
            "conditionFixes": len(cond_fix),
            "coupang": "대표 1건(/vp/products/6904721397) curl_cffi chrome124 403 Access Denied · web_fetch 403 crawl_http_403 → 차단 지속, 중단(쿠팡 항목 0건)",
            "expired72h": 0,
        },
        "lives": {
            "total": len(lives), "added": 0, "removed": 0,
            "naver": "12/19~12/26 캘린더 열림(dc:6 키즈·dc:2 푸드 대조, 신규 42건 모두 성인 건기식·홍삼·비타민 등 해당 없음 → 0건)",
            "kakao": "12/19~12/26 조회, 12/26 7건으로 오픈 확인(식품 3건 포함) — 신규 72건 중 육아·키즈·식료품/간식 대상 0건(성인 건기식·뷰티·여행·패션·생활) → 0건, 기존 12/26 2건(신세계푸드·돈시몬X티니핑) 유지",
            "earliest": "12/19 10:00 네이버(이미 시작된 방송 없음)",
        },
        "weekend": {"total": len(wk), "added": 7, "removed": 0, "rechecked": 9,
                    "recheckedIds": ["wk-09", "wk-28", "wk-34", "wk-38", "wk-39", "wk-40", "wk-42", "wk-44", "wk-45"],
                    "addedIds": ["wk-51", "wk-52", "wk-53", "wk-54", "wk-55", "wk-56", "wk-57"]},
        "imagesFilled": 0,
    },
    "sourcesNotes": "SOURCES.md 기록용 근거 메모는 work/20261219-0700/sources_notes.md 참조",
}

json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', OUT, 'UPD', UPD)
print('deals', len(out['deals']), 'lives', len(out['lives']), 'weekend', len(out['weekend']))
print('future checked:', [x['id'] for x in out['deals'] if x['checked'] > STAMP])
print('dup live urls:', len(lives) - len({x['url'] for x in lives}))
print('dup weekend ids:', len(wk) - len({x['id'] for x in wk}))
print('dup weekend urls:', len(wk) - len({x['url'] for x in wk}))
