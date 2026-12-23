# -*- coding: utf-8 -*-
import json, copy, re, datetime

W = '/workspace/subak-hotdeal/work/20261224-0700'
BASE = '/workspace/subak-hotdeal/deals.json'

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
SHORT = now.strftime('%m/%d %H:%M')
print('STAMP', STAMP)

d = json.load(open(BASE, encoding='utf-8'))
out = {}
out['updatedAt'] = NOWISO
out['note'] = d['note']

# ---------- 1) deals: 51건 확인 (가격 변동·품절·교체 0) ----------
targets = set(json.load(open(W + '/targets.json')))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
deals = copy.deepcopy(d['deals'])

n_ohou = n_29 = 0
for x in deals:
    if x['id'] not in targets:
        continue
    if x['source'] == '오늘의집':
        v = ver[x['id']]
        assert str(v['status']) == '200', (x['id'], v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
        html = open(W + '/pages/%s.html' % x['id'], encoding='utf-8').read()
        assert re.search(r'"goodsStatus":\s*"ON_SALE"', html), x['id']
        assert re.search(r'"isSelling":\s*true', html), x['id']
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (x['id'], live, x['price'])
        assert reg == x['was'], (x['id'], reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (x['id'], x['disc'])
        note = (' · %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·goodsStatus ON_SALE·isSelling true'
                '·isSoldOut false·isBuyable true·리뷰 %s) → 유지'
                % (SHORT, format(live, ','), format(reg, ','), x['disc'], v['rev']))
        x['sourceNote'] += note
        x['checked'] = STAMP
        n_ohou += 1
    elif x['source'] == '29CM':
        r = v29[x['id']]
        assert r.get('imp') and r.get('price_raw'), (x['id'], r)
        live = int(r['price_raw'].replace(',', '').replace('원', '').strip())
        assert live == x['price'], (x['id'], live, x['price'])
        strike = r.get('strike') or []
        reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x['was']
        assert reg == x['was'], (x['id'], reg, x['was'])
        assert r.get('soldout') is False, (x['id'], r)
        note = (' · %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·품절 표기 없음) → 유지'
                % (SHORT, format(live, ','), format(reg, ','), x['disc']))
        x['sourceNote'] += note
        x['checked'] = STAMP
        n_29 += 1

assert n_ohou == 46 and n_29 == 5, (n_ohou, n_29)

old = [x['id'] for x in deals if now - datetime.datetime.fromisoformat(x['addedAt']) >= datetime.timedelta(hours=72)]
assert old == [], old
oldest = sorted(deals, key=lambda x: x['addedAt'])[:3]
for o in oldest:
    print('  oldest', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

assert len(deals) == 100
assert len({x['id'] for x in deals}) == 100 and len({x['url'] for x in deals}) == 100
assert sum(1 for x in deals if x['checked'] == STAMP) == 51
out['deals'] = deals

# ---------- 2) lives: 지난 방송 0 · 신규 1 (네이버 dc:6 키즈) 받침 ----------
lives = copy.deepcopy(d['lives'])
past = [l['id'] for l in lives if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=now.tzinfo) <= now]
assert past == [], past
new_live = {
 "id": "lv-20261224-2094047",
 "date": "2026-12-24",
 "time": "11:00",
 "platform": "네이버 쇼핑라이브",
 "title": "[블루밍] 네추럴라이즈 브랜드데이 UP TO 75% 역대급 특가",
 "tag": "올해 마지막 혜택! UP TO 75%",
 "note": ("네추럴라이즈 · [스타터패키지] 네추럴라이즈 키즈 겨울왕국 자일리톨 아이스 스톤+틴케이스, 캘린더, 스티커 "
          "19,900원(정가 28,000원) · 키즈 비타민·칼슘·오메가3 꾸미 젤리 990원부터 · 어린이 비타민 젤리 키즈 종합 영양제 "
          "꾸미 혼합 3종 38,900원(정가 90,000원) 외 · 상품 19종 (%s 네이버 캘린더 dc:6 키즈 신규 확인)" % SHORT),
 "url": "https://shoppinglive.naver.com/livebridge/2094047",
 "image": "https://g-selected.pstatic.net/MjAyNjEyMTBfMjg2/MDAxNzk2ODc4MjUwNDEw.Eawu4kBwd6uSs8aZKyky1n_k8ETHOvMSs0hTgRneMbQg.tDgw6ukWwDGX-_qYSCRe4rl71GVhxnVfmICvHFHnh_Ag.JPEG/image.jpg"
}
assert not any(l['id'] == new_live['id'] for l in lives)
lives.append(new_live)
assert len(lives) == 65 and len({l['id'] for l in lives}) == 65
out['lives'] = lives

# ---------- 3) weekend ----------
wk = copy.deepcopy(d['weekend'])
assert len(wk) == 67
byid = {x['id']: x for x in wk}

# 3-1) 기존 일정 재확인 (HTTP 200 65건 + wk-10 web_fetch 1건 = 66건 / wk-26 403 유지)
rc = json.load(open(W + '/wk/wk_recheck.json', encoding='utf-8'))
rechecked = [i for i, v in rc.items() if v.get('status') == 200]
assert len(rechecked) == 65
rechecked.append('wk-10')

special = {
 'wk-10': (' · %s 서울숲컨서번시 페이지 정상 열림 확인(web_fetch · 가족생태나들이 겨울 12월~2월 매주 일요일 '
           '11:00~12:30·서울숲 방문자센터 앞·선착순 20명·무료·인터넷 예약 및 현장 접수 유지 — 다음 회차 12/27(일))' % SHORT),
 'wk-18': (' · %s 국립과천과학관 공식 페이지 정상 열림 확인(상설전시관·첨단기술관 유지) — 겨울방학 프로그램: '
           '크리스마스 선물보따리 Sci-POP 2.0(12.15~27·중앙홀 1층·무료 현장참여), 곤충생태관 〈크리스마스 속 곤충 톺아보기〉'
           '(12.19~27·무료), 중력연구소(12.25~2027.2.5·창작스튜디오·무료 현장참여), 소원을 들어주는 타임캡슐'
           '(12.5~27·창작공방·10세 이상·유료 사전예약), 양자세대 〈먼가 작고 귀여운 (중첩)상자〉(12.26~27·초등 3~4학년·사전예약)' % SHORT),
 'wk-69': (' · %s 서울시 미래한강본부 공식 페이지 재확인 — 평년보다 높은 기온으로 인공눈 생성에 어려움이 있어 개장일 연기 '
           '(12월 24일(목)→12월 31일(목)), 운영기간 2026.12.31~2027.2.14·09:00~17:00로 변경, 잠원 한강공원 눈썰매장은 '
           '수영장 리모델링 공사로 미운영 유지' % SHORT),
}
for i in rechecked:
    assert i in byid, i
    if i in special:
        byid[i]['weekendNote'] += special[i]
    else:
        byid[i]['weekendNote'] += ' · %s 공식 페이지 HTTP 200 정상 열림 확인(기존 기간·내용 유지)' % SHORT
    byid[i]['checked'] = STAMP
assert sum(1 for x in wk if x['checked'] == STAMP) == 66
assert byid['wk-26']['checked'] == '2026-12-17 07:19'

# wk-69 기간 정정 (개장일 연기)
old_p = byid['wk-69']['period']
assert old_p.startswith('2026.12.24'), old_p
byid['wk-69']['period'] = old_p.replace('2026.12.24(목) ~ 2027.2.14(일)', '2026.12.31(목) ~ 2027.2.14(일) (개장일 12/24→12/31 연기)')
assert byid['wk-69']['period'].startswith('2026.12.31')

# 3-2) 계절 예보 문구 최신화 (12/27 일요일·주말 기온)
t10 = byid['wk-10']['weekendNote'].replace(
    '이번 일요일 12/27은 영하권(-11~-2도)·눈 예보(낮 27%·밤 43%·하루 46%)로 매우 추워 방한 준비가 필요합니다(12/23 예보 갱신)',
    '이번 일요일 12/27은 영하권(-12~-1도)·눈 예보(강수확률 43~46%)로 매우 추워 방한 준비가 필요합니다(12/24 예보 갱신)')
assert t10 != byid['wk-10']['weekendNote']
byid['wk-10']['weekendNote'] = t10

t48 = byid['wk-48']['weekendNote'].replace(
    '이번 주말 12/26 -13~-6도·12/27 -12~-2도(눈 예보)',
    '이번 주말 12/26 -13~-7도·12/27 -12~-1도(눈 예보)')
assert t48 != byid['wk-48']['weekendNote']
byid['wk-48']['weekendNote'] = t48

# 3-3) 신규 11건 (크리스마스·연말 및 겨울방학 서울·경기)
new_wk = [
 {
  "id": "wk-88",
  "title": "광화문 역사탐험대 — 겨울방학 어린이 역사 미션 게임",
  "place": "서울 종로 · 광화문광장 일대 (집결: 감사의 정원 프리덤홀 안내데스크)",
  "period": "2026.12.26(토) ~ 2027.2.27(토) (매주 토요일 6회 · 10:00·11:00·13:00·14:00·15:00·16:00)",
  "weekendNote": ("무료 · 회차당 50명 선착순 사전예약(서울시 공공서비스예약, 12.18 14:00부터) · 1회 예약에 어린이 1명"
                  "(보호자는 별도 예약 없이 동반) · 주요 대상 초등학생 · 신문 형식 미션지를 따라 이순신 동상·세종대왕 동상·"
                  "감사의 빛 23 등 광화문광장 곳곳의 단서로 역사 퀴즈를 풀고 '나만의 비밀 신문' 완성 · 완주 인증 시 클리커 8종 중 1개 증정 · "
                  "회차 시작 5분 전까지 프리덤홀 안내데스크 도착·소요 40~60분 · 가벼운 눈·비에도 운영(폭설 시 변경 공지) · "
                  "문의 gwanghwa2027@gmail.com · @@ 서울시 내 손안에 서울·광화문광장 행사 페이지·서울시 공공서비스예약 확인").replace("@@", SHORT),
  "category": "전시·체험",
  "ages": ["kids"],
  "fee": "무료 (회차별 50명 사전예약)",
  "url": "https://mediahub.seoul.go.kr/archives/2020395",
  "image": "images/wk-88.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-89",
  "title": "한강바람축제 — 소망 연 만들기·오래 연 날리기·줄연 퍼포먼스",
  "place": "서울 영등포 · 여의도한강공원 한강버스 선착장 옆",
  "period": "2026.12.26(토) ~ 12.27(일) (13:00~18:00 · 1회 12:00~13:00 / 2회 14:00~15:00 / 3회 16:00~17:00)",
  "weekendNote": ("무료 · 사전예약(서울시 공공서비스예약, 12.11 10:00~12.22 17:00 마감) 및 잔여분 현장 접수 · 1일 300명(총 600명) · "
                  "만 12세 이하 보호자 동반 필수 · 소망 연 만들기·오래 연 날리기 대회(회차당 선착순 30명)·100개 줄연 퍼포먼스·"
                  "대형 양 연 전시 · 5호선 여의나루역 2번 출구 도보 5분·한강버스 여의도 선착장 도보 2분 · 우천 예보 시 행사 12시간 전 취소될 수 있음 · "
                  "문의 한강페스티벌 운영사무국 070-4705-8860 · @@ 서울시 미래한강본부 공식 행사 페이지·펀서울 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids", "family"],
  "fee": "무료 (사전예약·잔여분 현장)",
  "url": "https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=499&mid=538",
  "image": "images/wk-89.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-90",
  "title": "2026 양천 비체나라 페스티벌 — 세 개의 빛, 양천의 겨울",
  "place": "서울 양천 · 해누리분수광장(신정동)·오목공원(목동)·가로공원(신월동)",
  "period": "2026.11.27(금) ~ 2027.2.12(금) (점등 17:00 전후 · 해누리분수광장 11.27 / 오목공원 12.3 / 가로공원 12.18 점등식)",
  "weekendNote": ("무료 · 해누리분수광장 대형 트리(지난해보다 약 4m 높이)·선물 상자 조형물·눈사람 가족 포토존, 오목공원 눈꽃·별빛 조명과 "
                  "달토끼 조형물, 가로공원 '빛의 정원'(달빛 아치·꽃 조형물) · 2호선 신정네거리역 2번 출구 176m · "
                  "문의 양천구청 문화과 02-2620-3407 · @@ 서울시 펀서울 축제 페이지·양천저널·연합뉴스 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["infant", "toddler", "kids", "family"],
  "fee": "무료",
  "url": "https://festival.seoul.go.kr/festival/main/festivalView.do?festacode=586",
  "image": "images/wk-90.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-91",
  "title": "2026 마곡 위시 빌리지 — '빛의 성' 11m 크리스마스트리·미디어아트 월",
  "place": "서울 강서 · 마곡 문화의 거리 (5호선 발산역 1·9번 출구 앞 광장)",
  "period": "2026.11.27(금) ~ 12.28(월) (매일 17:00~23:00)",
  "weekendNote": ("무료 · 높이 11m 크리스마스트리와 루미나리에 조명 '빛의 성' · 2m가 넘는 눈사람·곰돌이 조형물, "
                  "'별빛 거리' 캐럴·크리스마스 미디어아트월, 포토존 · 5호선 발산역 1번 출구 광장(마곡동 797-13) · "
                  "문의 강서구청 문화예술과 02-2600-5890 · @@ 서울시 펀서울 축제 페이지·시민일보 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["infant", "toddler", "kids", "family"],
  "fee": "무료",
  "url": "https://festival.seoul.go.kr/festival/main/festivalView.do?festacode=489",
  "image": "images/wk-91.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-92",
  "title": "서울랜드 크리스마스 파티 — 쇼킹산타의 시크릿 선물찾기·불꽃놀이·크리스마스 365타운",
  "place": "경기 과천 · 서울랜드 (4호선 대공원역·서울랜드역 2번 출구)",
  "period": "2026.12.24(목) ~ 12.27(일) (선물찾기 12.24~25 11:00~17:00 · DJ 파티·불꽃놀이 12.24~25 19:30~20:00 · 크리스마스 365타운 12.25~27 · 눈썰매장 12.27 개장)",
  "weekendNote": ("서울랜드 이용권 별도(입장객 눈썰매장 무료) · '쇼킹산타의 시크릿 선물찾기' 12.24~25 11:00~17:00"
                  "(공식 SNS·앱 알림으로 시간대별 단서 공개, 캡슐 교환권으로 불꽃쇼 VIP 좌석권·푸드상품권·굿즈) · "
                  "'DJ와 함께하는 쇼킹산타의 시크릿 파티'와 크리스마스 불꽃놀이 12.24~25 19:30~20:00 지구별광장 · "
                  "12.25~27 겨울축제 '크리스마스 365타운'(쇼킹산타의 선물공장·도전! 배틀산타·랜덤플레이댄스, 8m 대형 산타 풍선, "
                  "크리스마스 마켓, 매일 밤 인공 눈·모닥불 마시멜로 체험) · 눈썰매장 12.27(일) 오픈(10:00~17:00·일반코스 120m·유아코스 50m) · "
                  "@@ 서울랜드 공지사항·보도자료·서울시 '신나는 서울의 겨울' 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids", "family"],
  "fee": "서울랜드 이용권 별도 (입장객 눈썰매장 무료)",
  "url": "https://seoulland.co.kr/notice/11070",
  "image": "images/wk-92.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-93",
  "title": "제22회 포천백운계곡 동장군축제 — 얼음낚시·눈썰매·얼음트리 포토존",
  "place": "경기 포천 · 백운계곡관광단지 일원 (이동면 포화로 259)",
  "period": "2026.12.24(목) ~ 2027.2.9(화) (48일간 · 09:00~17:00)",
  "weekendNote": ("일부 체험 유료 · 송어 얼음낚시·빙어 뜰채낚시·튜브 및 어린이 눈썰매·전통썰매·팽이치기·대형 얼음트리 포토존·"
                  "모닥불 구이 체험 · 기온과 얼음 상태에 따라 프로그램 운영이 달라질 수 있어 방문 전 확인 · "
                  "문의 백운계곡상인협동조합 031-536-9917 · @@ 문화체육관광부 지역축제 페이지·포천시 공식 포스터 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids", "family"],
  "fee": "일부 체험 유료",
  "url": "https://www.mcst.go.kr/site/s_culture/festival/festivalView.jsp?pSeq=12109",
  "image": "images/wk-93.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-94",
  "title": "2026 법원읍 눈내리는 초리골 눈썰매장 — 눈썰매 슬로프·눈놀이장·빙어잡기",
  "place": "경기 파주 · 초리골 눈썰매장 (법원읍 초리골길 284-16)",
  "period": "2026.12.24(목) ~ 2027.2.14(일) (매일 10:00~17:00 · 입장 마감 16:00 · 연중무휴)",
  "weekendNote": ("현장가 대인(14~64세) 15,000원 / 소인(24개월~13세) 12,000원 · 온라인(네이버·와그) 대인 11,900원·소인 10,500원 · "
                  "24개월 미만·65세 이상 무료(증빙 지참) · 바이킹·회전그네·빙어잡기 각 6,000원 / 유로번지 9,000원 별도 · "
                  "넓은 눈놀이장·포토존·무료 주차 · 문의 031-953-8803 · @@ 파주시청 새소식·경기도뉴스포털·운영사 공지 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids", "family"],
  "fee": "대인 15,000원 / 소인 12,000원 (온라인 11,900/10,500원 · 24개월 미만·65세 이상 무료)",
  "url": "https://www.paju.go.kr/tour/user/board/BD_board.view.do?bbsCd=2001&q_ctgCd=1003&seq=20261207111709611",
  "image": "images/wk-94.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-95",
  "title": "남양주 어린이비전센터 사계절썰매장 — 겨울시즌 개장·사계절 슬로프",
  "place": "경기 남양주 · 남양주어린이비전센터 사계절썰매장 (진접읍 해밀예당1로 96)",
  "period": "2026.12.19(토) ~ 2027.2.28(일) (화~일 10:00~18:00 · 정비 13:00~14:30 · 매주 월요일·1.1·설 전일·당일 휴장)",
  "weekendNote": ("종일권 일반 13세 이상 9,000원·12세 이하 7,500원(남양주시민 7,200/6,000원) · 오전·오후권 일반 8,100/6,600원"
                  "(남양주시민 6,300/5,300원) · 오전·오후 각 270명·종일권 30명 사전예약제 · 5세 미만 보호자 동반 2인승 튜브 탑승 · "
                  "물고기 뜨기 체험·크리스마스 포토존·전통놀이 체험 · 문의 남양주도시공사 031-560-1561~2 · "
                  "@@ 남양주시청소년수련관 공지·뉴시스 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids"],
  "fee": "종일권 9,000원/7,500원 · 오전·오후권 8,100원/6,600원 (남양주시민 할인)",
  "url": "https://4season.ncuc.or.kr/youth/843?action=read&action-value=633ca6066bd392ed3dd6cac00d65947e",
  "image": "images/wk-95.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-96",
  "title": "용인시청소년수련원 동계 썰매장 — 70m 에버슬라이드·VR 체험존",
  "place": "경기 용인 · 용인시청소년수련원 (처인구 양지읍 죽양대로 2071번길 50)",
  "period": "2026.12.19(토) ~ 2027.2.21(일) (매일 10:00~17:00)",
  "weekendNote": ("썰매장 10,000원(25세 이상)·9,000원(16~24세)·8,000원(8~15세)·7,000원(36개월~7세) · 용인시민 40% 할인 · "
                  "36개월 미만·65세 이상 무료(썰매 탑승 불가) · 길이 70m 튜브 썰매 '에버슬라이드'·실내 VR 체험존·야외 테마 체험 · "
                  "문의 031-337-2321 · @@ 용인시청소년수련원 공식 홈페이지·연합뉴스 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids"],
  "fee": "36개월~7세 7,000원 · 8~15세 8,000원 · 16~24세 9,000원 · 25세 이상 10,000원 (용인시민 40% 할인)",
  "url": "https://www.yiyf.or.kr/yytc/lay1/S48T808C832/contents.do",
  "image": "images/wk-96.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-97",
  "title": "안산썰매장 — 120m 9레인 대형 슬로프·60m 유아 슬로프",
  "place": "경기 안산 · 안산썰매장 (단원구 동산로 179, 백운공원 내 · 4호선 초지역 도보 3분)",
  "period": "2026.12.24(목) ~ 2027.2.6(토) (10:00~17:00 · 1부 10:00~13:00 / 2부 14:00~17:00 · 정비 13:00~14:00 · 매주 월요일 휴장)",
  "weekendNote": ("성인(18세 이상) 7,000원 · 청소년·군인 5,000원 · 어린이(4~12세) 4,000원 · 36개월 미만·65세 이상·임산부 무료"
                  "(썰매 탑승 제한) · 12세 이하 보호자 동반 필수(동반 보호자 1명 50% 할인) · 20명 이상 단체 평일 50% 할인(7일 전 예약) · "
                  "동시 입장 1,000명 제한 · 신장 130cm 미만 유아 슬로프 이용 · 주말·공휴일 무료 셔틀버스"
                  "(안산POSTBI센터 주차장↔안산썰매장, 첫차 09:30·막차 17:30) · 문의 031-8085-7444 · "
                  "@@ 안산도시공사 공식 홈페이지·연합뉴스 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids", "family"],
  "fee": "어린이 4,000원 · 청소년 5,000원 · 성인 7,000원 (36개월 미만·65세 이상 무료)",
  "url": "https://www.ansanuc.net/homenew/12372/40386/contents.do",
  "image": "images/wk-97.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-98",
  "title": "2026 송파구 하하호호 눈썰매장 — 60m 대형 얼음 슬라이드·전통 얼음썰매",
  "place": "서울 송파 · 가든파이브라이프 중앙광장 (충민로 66 · 8호선 장지역 4번 출구)",
  "period": "2026.12.30(수) ~ 2027.1.31(일) (10:00~17:00 · 매시 45분 운영·15분 휴장 · 휴게 12:00~13:00 · 휴장일 없음)",
  "weekendNote": ("무료(동반 가족 포함) · 대상 3세~12세 미만 아동 · 대형 얼음 슬라이드 60m·소형 30m(5~7세)·전통 얼음썰매장·"
                  "눈놀이터·왁뿌볼·전통놀이 체험 · 주말 마술쇼·벌룬쇼 등 가족 공연 · 스마트 대기 시스템·썰매 자동 이송 장치 · "
                  "동시 이용 400명 이내 · 문의 송파구청 생활체육과 02-2147-5137 · "
                  "@@ 가든파이브라이프 공지·송파구 소식지·연합뉴스 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids"],
  "fee": "무료",
  "url": "https://www.garden5life.com/home/m_view.php?ps_boid=64&ps_db=b5",
  "image": "images/wk-98.jpg",
  "checked": STAMP
 },
]
for n in new_wk:
    assert n['id'] not in byid, n['id']
wk.extend(new_wk)
assert len(wk) == 78
assert len({x['id'] for x in wk}) == 78 and len({x['url'] for x in wk}) == 78
out['weekend'] = wk

weekend_note = (
 ("%s 기준 · " % STAMP) + "오늘(12/24 목)은 수원·서울·인천 대체로 흐림 -1~6도(서울 0~5도·인천 -1~6도)입니다. 눈·비 소식 없이 하루 종일 강수확률 0%이고, "
 "수원 예보(Apple WeatherKit)는 오전 7시 -1도에서 낮 14~16시 6도로 올라 밤 2~3도로 내려갑니다. 해는 수원 07:43에 떠 17:19에 지고(서울 07:44·17:18, 인천 07:45·17:20). "
 "미세먼지는 AirKorea 12/24 06:00 실측 기준 수원 신풍동 PM10 31·PM2.5 31 '보통', 서울 용산구 PM10 52 '보통'·PM2.5 47 '나쁨', 인천 신흥 PM10 70 '보통'·PM2.5 59 '나쁨'으로 서울·인천은 초미세먼지 농도가 높으니 외출 시 보건용 마스크를 챙기세요. "
 "12/25(금) 성탄절은 대체로 맑음, 수원·서울 -10~2도(인천 -9~3도)에 바람 18~25km/h로 아침이 크게 춥고 체감온도는 더 낮겠습니다. "
 "이번 주말(12/26 토~12/27 일)도 영하권입니다: 수원 12/26 맑음 -13~-7도·강수확률 0%(낮 바람 17km/h) / 12/27 눈날림 -12~-1도·43%(낮 29%·밤 30%), "
 "서울 12/26 맑음 -13~-7도·0%(바람 16km/h) / 12/27 눈 -12~-1도·46%(낮 29%), 인천 12/26 대체로 맑음 -11~-5도·0%(바람 22km/h) / 12/27 눈 -12~0도·53%(낮 41%). "
 "토요일은 맑지만 강한 바람에 체감온도가 더 낮고, 일요일은 눈이 내리겠으니 야외는 짧게, 실내 위주로 계획하고 해가 지기 전(17:19~17:22)에 마무리하세요. 12/28(월)도 눈날림 예보(수원 42%·서울 43%·인천 47%), 12/29~31은 구름 조금에 -8~2도로, 2027년 1/1은 -7~-2도로 맑겠습니다. "
 "**중요 변경: 한강공원 눈썰매장(뚝섬·여의도)은 평년보다 높은 기온으로 인공눈 생성이 어려워 개장일이 12/24(목)→12/31(목)로 연기됐습니다**(운영 12.31~2027.2.14·09:00~17:00, 잠원은 수영장 리모델링으로 미운영). "
 "이번 주말 꼭 갈 곳(12/27 마지막 날이 많은 곳): 강남아이즈 미디어 윈터페스타(삼성역, 12:00~22:00)·한강플플 크리스마스 캔디케인·2026 로맨틱한강 크리스마스 마켓(뚝섬, 13:00~21:00)·봄ON한강(여의도, 12/26~27)·한강바람축제 소망 연 만들기(여의도, 12/26~27 13:00~18:00)·스타필드 고양 별빛 소원숲(~12.27)·고양시 선인장식물원 크리스마스존(~12.27·야간 20시)·경기도어린이박물관 '안녕, 크리스마스'(12.25~27)·경기북부어린이박물관 '크리스마스가 자라는 숲'(12/26 '산타의 작은 작업실' 11:00~16:00)·스타필드 코엑스몰 크리스마스 홀리데이 마켓(~12.27)·산리오캐릭터즈 Christmas Gift Shop(~12.27)·인천아트플랫폼 그리다 크리스마스(~12.27)·용인자작나무숲 크리스마스마켓(~12.27)·송도문화마루 《목소리 음악대》(~12.27)·THE SKY184 Lighting the Sky(~12.27)·서울어린이대공원 산타마을(~12.27)·서울시립과학관 일상실험실(12/27 13:00~17:00 마지막 회차)·서울식물원 야간개장(12.24~27 18:30~20:30)·양천 비체나라 페스티벌(~2027.2.12)·마곡 위시 빌리지(~12.28). "
 "12/24~27 크리스마스 연휴에는 서울랜드 크리스마스 파티(24~25 불꽃놀이 19:30~20:00·25~27 크리스마스 365타운·27일 눈썰매장 개장), 포천백운계곡 동장군축제(12.24 개막~2.9), 파주 초리골 눈썰매장(12.24~2.14), 안산썰매장(12.24~2.6), 도봉 아동·청소년 윈터파크(12.24~1.31), SLP 어린이회관 눈썰매장(12.24~3.1), 광화문 마켓·서울라이트 광화문·서울빛초롱축제(청계천)도 좋습니다. "
 "겨울방학 신규·추천: 광화문 역사탐험대(12.26~2027.2.27 매주 토요일·무료·서울시 공공서비스예약), 송파 하하호호 눈썰매장(12.30~1.31·무료·3~12세), 남양주 어린이비전센터 사계절썰매장(~2.28), 용인시청소년수련원 눈썰매장(~2.21), 국립과천과학관 겨울방학 프로그램(크리스마스 Sci-POP 2.0 12.15~27·중력연구소 12.25~2.5 무료), 국립현대미술관 과천 어린이미술관 《오~감각미술관》(~2.21·무료). "
 "새로 추가한 일정 11건: 광화문 역사탐험대(12.26~2.27·무료)·한강바람축제(12.26~27·무료)·양천 비체나라 페스티벌(11.27~2.12·무료)·마곡 위시 빌리지(11.27~12.28·무료)·서울랜드 크리스마스 파티(12.24~27)·포천백운계곡 동장군축제(12.24~2.9)·파주 초리골 눈썰매장(12.24~2.14)·남양주 어린이비전센터 사계절썰매장(12.19~2.28)·용인시청소년수련원 눈썰매장(12.19~2.21)·안산썰매장(12.24~2.6)·송파 하하호호 눈썰매장(12.30~1.31·무료). "
 "지난 일정 정리: 12/23(수) 이전에 끝난 당일성 일정은 없어 제거 0건이며, 기존 67건 중 66건 재확인(HTTP 200, wk-10은 web_fetch)·wk-26(HTTP 403)만 checked 유지 → 67건 + 신규 11건 = 78건입니다. (출처: Apple Weather · AirKorea)"
)
out['weekendNote'] = weekend_note
out['weekendUpdatedAt'] = NOWISO

summary = {
 "deals": {
  "total": 100,
  "verified": 51,
  "groups": [
   "2026-12-23 21:12 (25건: 오늘의집 20·29CM 5)",
   "2026-12-23 22:11 (26건: 오늘의집 26)"
  ],
  "kept": 51,
  "replaced": 0,
  "replacedIds": [],
  "priceChange": 0,
  "soldOut": 0,
  "conditionFixes": 0,
  "ohouCheck": "오늘의집 46건 — sellingPrice·regularPrice·isSoldOut false·isBuyable true·goodsStatus ON_SALE·isSelling true 전건 일치",
  "coupang": "대표 1건(/vp/products/6904721397) curl_cffi chrome124·chrome110 403 Access Denied → 차단 지속, 즉시 중단(쿠팡 항목 0건)",
  "expired72h": 0,
  "expired72hNote": "addedAt 기준 72시간 경과 0건 — 가장 오래된 new-20261221-1(2026-12-21 09:14 등록)이 69.8시간 경과로 오늘 09:14경 72시간 도달 예정",
  "oldest": oldest[0]['id'] + ' (' + oldest[0]['addedAt'] + ')'
 },
 "lives": {
  "total": 65,
  "added": 1,
  "removed": 0,
  "addedIds": ["lv-20261224-2094047"],
  "naver": "12/24~12/31 캘린더 조회(dc:6 키즈·dc:2 푸드). dc:6 키즈 신규 1건 — 네추럴라이즈 브랜드데이(키즈 겨울왕국 자일리톨·키즈 꾸미 영양제, 12/24 11:00) → 추가. dc:6 키즈 나머지 신규 0건. dc:2 푸드 신규 16건은 전부 성인 건기식·영양제(덴프스·네추럴라이즈 외 헬스헬퍼 맥스컷·비에날씬·뉴트리 에버콜라겐·하루틴·CJ웰케어·유한양행·닥터프로그램 마더스케어·달바 비거너리)·커피(에센티아팩토리) → 제외.",
  "kakao": "12/24~12/31 조회, 신규 56건 모두 뷰티·패션·여행·테크·리빙·성인 건기식/다이어트/커피 등으로 육아·키즈·식료품/간식 대상 0건. 'Thinkway 토체프101'은 기계식 키보드, '마른파이브 성인/키즈 보온내의'는 성인 보온내의, '미루꾸커피'·돌체구스토·플랜잇은 커피·커피머신으로 제외.",
  "earliest": "12/24 08:30 카카오 쇼핑라이브(메리위칙) — 07:2x 기준 이미 시작된 방송 0건"
 },
 "weekend": {
  "total": 78,
  "added": 11,
  "removed": 0,
  "rechecked": 66,
  "recheckFailed": ["wk-26(HTTP 403 — checked 2026-12-17 07:19 유지)"],
  "recheckedIds": sorted(rechecked),
  "addedIds": [n['id'] for n in new_wk],
  "removedIds": [],
  "updated": [
   "wk-69 한강 눈썰매장: 개장일 12/24→12/31 연기(기온 상승·인공눈 생성 어려움), 운영 12.31~2027.2.14로 기간 정정",
   "wk-18 국립과천과학관: 겨울방학 프로그램(크리스마스 Sci-POP 2.0·중력연구소·곤충생태관 등) 근거 추가",
   "wk-10·wk-48: 12/26~27 기온·강수확률 예보 최신화"
  ]
 },
 "imagesFilled": 11
}
out['summary'] = summary

sources = """# 2026-12-24 07시(목) 파트 1 갱신 메모

## 1) 핫딜 51건 확인 · 72시간 경과 0건 · 교체 0건
- 대상: `checked` 2026-12-23 21:12 25건(오늘의집 20·29CM 5) + 2026-12-23 22:11 26건(오늘의집 26) = 51건.
- 오늘의집 46건: curl_cffi `chrome124` 상품 페이지 200, `sellingPrice`·`regularPrice`·`isSoldOut=false`·`isBuyable=true`·`goodsStatus: "ON_SALE"`·`isSelling: true` 전건 일치 → 유지. `checked` 2026-12-24 07:xx 갱신.
- 29CM 5건: curl_cffi `chrome110` 200, 화면 표시가·정가 일치, 품절 표기 없음 → 유지.
- 쿠팡: 대표 1건(6904721397) `chrome124`·`chrome110` 403 Access Denied → 차단 지속, 즉시 중단(쿠팡 항목 0건).
- 72시간 경과(addedAt 기준): 0건. 가장 오래된 `new-20261221-1`(2026-12-21 09:14 등록)이 69.8시간 경과로 오늘 09:14경 72시간 도달 예정이라 다음 회차 교체 확인 필요.
- `checked`는 오늘 확인한 51건만 `2026-12-24 07:xx`로 갱신. 나머지 49건의 `checked`는 유지.

## 2) 라이브 편성표 64 → 65건 (추가 1 · 제거 0)
- 07:2x 이전 방송 0건(가장 이른 방송 12/24 08:30 카카오 쇼핑라이브 '메리위칙! WITH 잇섭').
- 네이버 캘린더(dc:6 키즈·dc:2 푸드, 12/24~12/31) 신규 17건 중 1건 추가:
  - `lv-20261224-2094047` [블루밍] 네추럴라이즈 브랜드데이 UP TO 75% 역대급 특가 — 12/24 11:00, 키즈 겨울왕국 자일리톨 아이스 스톤(19,900원)·키즈 꾸미 영양제(990원부터)·키즈 종합 영양제 꾸미 혼합 3종(38,900원) 등 상품 19종, `https://shoppinglive.naver.com/livebridge/2094047`, 이미지 `g-selected.pstatic.net` og:image(HTTP 200).
- 제외: dc:2 푸드 신규 16건 — 덴프스·헬스헬퍼 맥스컷(다이어트)·비에날씬·뉴트리 에버콜라겐·하루틴 비타민C·CJ웰케어·유한양행·닥터프로그램 마더스케어(임산부 영양제)·달바 비거너리·에센티아팩토리(커피) 등 성인 건기식·다이어트·커피.
- 카카오 캘린더(12/24~12/31) 신규 56건: 뷰티·패션·여행·테크·리빙·성인 건기식/다이어트·커피 등으로 육아·키즈·식료품/간식 대상 0건.

## 3) 주말 나들이 67 → 78건 (제거 0 · 신규 11 · 재확인 66)
- 12/23(수) 이전 종료된 당일성 일정 0건 제거.
- 재확인: 66건 공식 페이지 HTTP 200(65건) + wk-10 web_fetch(1건) → `checked` 2026-12-24 07:xx 갱신 + 근거 추가. `wk-26`(롯데타운 크리스마스 마켓)은 HTTP 403이라 `checked` 2026-12-17 07:19 유지.
- **중요 정정 — `wk-69` 한강 눈썰매장**: 서울시 미래한강본부 공식 페이지에서 평년보다 높은 기온으로 인공눈 생성이 어려워 개장일을 12/24(목)→12/31(목)로 연기함을 확인. 운영기간을 2026.12.31~2027.2.14(09:00~17:00)로 정정. 잠원 한강공원 눈썰매장은 수영장 리모델링 공사로 미운영 유지.
- 보완: `wk-18` 국립과천과학관에 겨울방학 프로그램(크리스마스 선물보따리 Sci-POP 2.0 12.15~27·곤충생태관 이벤트 12.19~27·중력연구소 12.25~2027.2.5·소원 타임캡슐 12.5~27·양자세대 중첩상자 12.26~27) 근거 추가. `wk-10`·`wk-48`의 12/26~27 기온·강수확률 문구를 12/24 예보로 최신화.
- 신규 11건(공식 페이지·기간·장소·요금·이미지 확인, `subak-hotdeal/images/` 로컬 저장):
  - wk-88 광화문 역사탐험대(2026.12.26~2027.2.27 매주 토요일 6회·무료·회차 50명 사전예약·초등학생) — `images/wk-88.jpg` 760×475
  - wk-89 한강바람축제(2026.12.26~27 13:00~18:00·여의도한강공원·무료·사전예약) — `images/wk-89.jpg` 1024×683
  - wk-90 2026 양천 비체나라 페스티벌(2026.11.27~2027.2.12·해누리분수광장·오목공원·가로공원·무료) — `images/wk-90.jpg` 1080×1350
  - wk-91 2026 마곡 위시 빌리지(2026.11.27~12.28 17:00~23:00·발산역 광장·무료) — `images/wk-91.jpg` 1013×1350
  - wk-92 서울랜드 크리스마스 파티(2026.12.24~27·쇼킹산타 선물찾기·불꽃놀이·크리스마스 365타운·눈썰매장 12.27 개장) — `images/wk-92.jpg` 600×357
  - wk-93 제22회 포천백운계곡 동장군축제(2026.12.24~2027.2.9·09:00~17:00·얼음낚시·눈썰매) — `images/wk-93.jpg` 800×1129
  - wk-94 파주 초리골 눈썰매장(2026.12.24~2027.2.14·10:00~17:00·대인 15,000원/소인 12,000원·온라인 11,900/10,500원) — `images/wk-94.jpg` 1200×865
  - wk-95 남양주 어린이비전센터 사계절썰매장(2026.12.19~2027.2.28·화~일 10:00~18:00·종일권 9,000/7,500원) — `images/wk-95.jpg` 720×540
  - wk-96 용인시청소년수련원 동계 썰매장(2026.12.19~2027.2.21·10:00~17:00·7,000~10,000원·용인시민 40% 할인) — `images/wk-96.jpg` 301×430
  - wk-97 안산썰매장(2026.12.24~2027.2.6·10:00~17:00·어린이 4,000원~성인 7,000원·월 휴장) — `images/wk-97.jpg` 520×305
  - wk-98 송파 하하호호 눈썰매장(2026.12.30~2027.1.31 10:00~17:00·무료·3~12세) — `images/wk-98.jpg` 1000×1330
- 주말 날씨·대기질: Apple WeatherKit(수원·서울·인천, 12/24~1/1) · AirKorea 12/24 06:00 실측 기준으로 `weekendNote` 전면 갱신. 오늘 12/24 흐림 -1~6도·강수확률 0%, 12/25 맑음 -10~2도(바람 18~25km/h), 12/26 맑음 -13~-7도(서울 -13~-7·인천 -11~-5), 12/27 눈 -12~-1도(서울 -12~-1·인천 -12~0, 강수확률 43~53%), 12/28 눈날림. 초미세먼지 실측 서울 용산 47·인천 신흥 59 '나쁨', 수원 신풍동 31 '보통'.
"""
sources = sources.replace('2026-12-24 07:xx', STAMP).replace('07:2x', SHORT[6:])
out['sourcesNotes'] = sources

with open('/workspace/subak-hotdeal/work/draft_part1.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

print('saved draft_part1.json')
print('deals', len(out['deals']), 'lives', len(out['lives']), 'weekend', len(out['weekend']))
print('checked new', sum(1 for x in out['deals'] if x['checked'] == STAMP))
print('weekend checked new', sum(1 for x in out['weekend'] if x['checked'] == STAMP))
print('weekend ids tail', [x['id'] for x in out['weekend']][-14:])
