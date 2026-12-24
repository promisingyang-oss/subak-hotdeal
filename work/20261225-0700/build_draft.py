# -*- coding: utf-8 -*-
import json, copy, re, datetime

W = '/workspace/subak-hotdeal/work/20261225-0700'
BASE = '/workspace/subak-hotdeal/deals.json'

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
STAMP = '2026-12-25 07:26'
NOWISO = '2026-12-25T07:26:00+09:00'
SHORT = '12/25 07:26'
print('STAMP', STAMP)

d = json.load(open(BASE, encoding='utf-8'))
out = {}
out['updatedAt'] = NOWISO
out['note'] = d['note']

# ---------- 1) deals: 45건 확인 (가격 변동·품절 0) + 72시간 도래 2건 교체 ----------
targets = set(json.load(open(W + '/targets.json')))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))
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
        note = (' · %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)'
                '·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지'
                % (SHORT, format(live, ','), format(reg, ','), x['disc'], v['rev']))
        x['sourceNote'] += note
        x['checked'] = STAMP
        n_ohou += 1
    elif x['source'] == '29CM':
        r = v29[x['url'].split('/products/')[1]]
        assert str(r['status']) == '200', (x['id'], r)
        live = int(r['totalDiscountedItemPrice'])
        reg = int(r['consumerPrice'])
        assert live == x['price'], (x['id'], live, x['price'])
        assert reg == x['was'], (x['id'], reg, x['was'])
        assert r['avail'] == 'InStock' and r['soldOutOpt'] == 0 and r['soldword'] is False, (x['id'], r)
        if r.get('reviews'):
            rv = '리뷰 %s(%s)' % (r['reviews'], int(r['rating']) if r['rating'] else '-')
        else:
            rv = '리뷰 없음'
        note = (' · %s 재확인(29CM %s원·정가 %s원(%d%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지'
                % (SHORT, format(live, ','), format(reg, ','), x['disc'], rv))
        x['sourceNote'] += note
        x['checked'] = STAMP
        n_29 += 1

assert n_ohou == 40 and n_29 == 5, (n_ohou, n_29)

# 72시간 규칙: addedAt 기준 72시간 경과/임박(new-20261222-1·-2: addedAt 12-22 07:34 → 12-25 07:34 도달)
expired = [x for x in deals if now - datetime.datetime.fromisoformat(x['addedAt']) >= datetime.timedelta(hours=72)]
print('expired>=72h:', [(x['id'], x['addedAt']) for x in expired])
assert [x['id'] for x in expired] == [], [x['id'] for x in expired]
due_soon = sorted(deals, key=lambda x: x['addedAt'])[:6]
for o in due_soon:
    print('  oldest', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h',
          'due', (datetime.datetime.fromisoformat(o['addedAt']) + datetime.timedelta(hours=72)).strftime('%m-%d %H:%M'))

replace_ids = ['new-20261222-1', 'new-20261222-2']
for i in replace_ids:
    assert any(x['id'] == i for x in deals), i

new_deals = [
 {
  "id": "new-20261225-1",
  "name": "베베앙 아기물티슈 [10+10팩] 프리미엄 73평량 클래스 캡형 70매 20팩",
  "brand": "베베앙 아기물티슈",
  "price": 36700,
  "was": 77960,
  "disc": 52,
  "unitLabel": "1매당",
  "unitValue": 26,
  "unitBase": 1400,
  "unitWord": "매",
  "badges": ["무료배송"],
  "condition": ("77,960 → 36,700원(52%) · 무료배송(제주/도서 3,000원) · 70매×20팩(1,400매)·1매당 26원 · "
                "지금 주문 시 12/28(월) 출발 · 12/30(수) 이내 도착 92% · 리뷰 20,519(4.9) · 구매 4위 물티슈 순위"),
  "source": "오늘의집",
  "sourceNote": ("2026-12-25 07:26 오늘의집 상품 페이지 확인 · 정가 77,960원 → 36,700원(52%) · 베베앙 아기물티슈 [10+10팩] "
                 "프리미엄 73평량 클래스 캡형 70매 20팩(70매×20팩=1,400매·1매당 26원·455g) · 무료배송(제주도/도서산간 3,000원) · "
                 "지금 주문 시 12/28(월) 출발·12/30(수) 이내 도착 예정 92% · 최대 10% 결제할인(카카오페이) · "
                 "재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · "
                 "평점 4.9·리뷰 20,519·스타일링샷 7,522·문의 154 · 구매 4위 물티슈 순위 · "
                 "이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-22 07:34)한 "
                 "스마트에코 비바체 대용량 100매 20팩 캡형 아기물티슈(new-20261222-1, 30,000원)를 내려 같은 기저귀·물티슈 "
                 "카테고리 새 특가로 대체 등록"),
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/2180249",
  "refUrl": "",
  "note": "베베앙 아기물티슈 프리미엄 73평량 클래스 캡형 70매×20팩(1,400매, 1매당 26원). 52% 할인 36,700원, 무료배송, 구매 4위, 리뷰 20,519(4.9).",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧻",
  "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-214675716886528.jpg?w=1200",
  "addedAt": NOWISO
 },
 {
  "id": "new-20261225-2",
  "name": "킨도 오슬림 에어쿨쿨 팬티형 4단계 ~ 7단계 1BOX(4팩)",
  "brand": "킨도",
  "price": 66300,
  "was": 94000,
  "disc": 29,
  "unitLabel": "1팩당",
  "unitValue": 16575,
  "unitBase": 4,
  "unitWord": "팩",
  "badges": ["무료배송"],
  "condition": ("94,000 → 66,300원(29%) · 무료배송(제주/도서 5,000원) · 1BOX 4팩(1팩당 16,575원)·4단계~7단계 · "
                "지금 주문 시 12/28(월) 출발 · 12/30(수) 이내 도착 98% · 리뷰 256(4.9) · 구매 13위 일회용·수영장기저귀 순위"),
  "source": "오늘의집",
  "sourceNote": ("2026-12-25 07:26 오늘의집 상품 페이지 확인 · 정가 94,000원 → 66,300원(29%) · 킨도 오슬림 에어쿨쿨 팬티형 "
                 "기저귀 4단계~7단계 1BOX(4팩·1팩당 16,575원) · 무료배송(제주도/도서산간 5,000원) · "
                 "지금 주문 시 12/28(월) 출발·12/30(수) 이내 도착 예정 98% · 최대 10% 결제할인(카카오페이)·월 11,050원(6개월) 무이자할부 · "
                 "재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · "
                 "평점 4.9·리뷰 256·스타일링샷 88 · 구매 13위 일회용·수영장기저귀 순위 · "
                 "이미지 og:image HTTP 200·1200×1200(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-22 07:34)한 "
                 "OLOLA 오로라 전품목 팬티/밴드형 낮밤기저귀 4+4팩(총8팩) 골라담기(new-20261222-2, 73,800원)를 내려 같은 "
                 "기저귀·물티슈 카테고리 새 특가로 대체 등록"),
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/4331901",
  "refUrl": "",
  "note": "킨도 오슬림 에어쿨쿨 팬티형 기저귀 4~7단계 1BOX(4팩, 1팩당 16,575원). 29% 할인 66,300원, 무료배송, 구매 13위, 리뷰 256(4.9).",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧷",
  "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-538767312998464.jpg?w=1200",
  "addedAt": NOWISO
 },
]
deals.extend(new_deals)
# 기존 규칙(12/23 11시 대량 교체)처럼 이전 상품 자리에 새 상품을 같은 순서로 끼워 넣는다
for old_i, new_i in zip(replace_ids, ['new-20261225-1', 'new-20261225-2']):
    oi = next(k for k, x in enumerate(deals) if x['id'] == old_i)
    ni = next(k for k, x in enumerate(deals) if x['id'] == new_i)
    item = deals.pop(ni)
    deals[oi] = item

assert len(deals) == 100
assert len({x['id'] for x in deals}) == 100 and len({x['url'] for x in deals}) == 100
assert sum(1 for x in deals if x['checked'] == STAMP) == 45
assert sum(1 for x in deals if x['checked'] not in (STAMP,)) == 55
oldest = sorted(deals, key=lambda x: x['addedAt'])[:3]
out['deals'] = deals

# ---------- 2) lives: 지난 방송 0 · 신규 0 (63 유지) ----------
lives = copy.deepcopy(d['lives'])
past = [l['id'] for l in lives if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=now.tzinfo) <= now]
assert past == [], past
assert len(lives) == 63 and len({l['id'] for l in lives}) == 63
out['lives'] = lives

# ---------- 3) weekend ----------
wk = copy.deepcopy(d['weekend'])
assert len(wk) == 78
byid = {x['id']: x for x in wk}

rc = json.load(open(W + '/wk/wk_recheck.json', encoding='utf-8'))
rechecked = [i for i, v in rc.items() if v.get('status') == 200]
print('recheck 200:', len(rechecked))
assert len(rechecked) == 76
rechecked.append('wk-10')
assert byid['wk-26']['checked'] == '2026-12-17 07:19'

special = {
 'wk-10': (' · %s 서울숲컨서번시 페이지 정상 열림 확인(web_fetch · 가족생태나들이 겨울 12월~2월 매주 일요일 '
           '11:00~12:30·서울숲 방문자센터 앞·선착순 20명·무료·인터넷 예약 및 현장 접수 유지 — 다음 회차 12/27(일))' % SHORT),
 'wk-69': (' · %s 서울시 미래한강본부 공식 페이지 재확인 — 개장일 12/31(목) 연기·운영기간 2026.12.31~2027.2.14·'
           '09:00~17:00 유지(잠원은 수영장 리모델링으로 미운영)' % SHORT),
}
for i in rechecked:
    assert i in byid, i
    if i in special:
        byid[i]['weekendNote'] += special[i]
    else:
        byid[i]['weekendNote'] += ' · %s 공식 페이지 HTTP 200 정상 열림 확인(기존 기간·내용 유지)' % SHORT
    byid[i]['checked'] = STAMP
assert sum(1 for x in wk if x['checked'] == STAMP) == 77
assert byid['wk-26']['checked'] == '2026-12-17 07:19'

# 계절 예보 문구 최신화 (12/25 예보)
t10 = byid['wk-10']['weekendNote'].replace(
    '이번 일요일 12/27은 영하권(-12~-1도)·눈 예보(강수확률 43~46%)로 매우 추워 방한 준비가 필요합니다(12/24 예보 갱신)',
    '이번 일요일 12/27은 영하권(-12~-2도)·눈 예보(강수확률 45~51%)로 매우 추워 방한 준비가 필요합니다(12/25 예보 갱신)')
assert t10 != byid['wk-10']['weekendNote']
byid['wk-10']['weekendNote'] = t10

t48 = byid['wk-48']['weekendNote'].replace(
    '이번 주말 12/26 -13~-7도·12/27 -12~-1도(눈 예보)',
    '이번 주말 12/26 -13~-6도·12/27 -12~-2도(눈 예보)')
assert t48 != byid['wk-48']['weekendNote']
byid['wk-48']['weekendNote'] = t48

# 신규 5건
new_wk = [
 {
  "id": "wk-99",
  "title": "2026 성북구 겨울 눈놀이터 '성북 윈터 빌리지' — 아이스링크·얼음 봅슬레이·에어바운스",
  "place": "서울 성북 · 우이천 다목적광장(석관동 376 일대, 6호선 석계역 4번 출구)",
  "period": "2026.12.25(금) ~ 2027.1.24(일) (10:00~17:00 · 매주 월요일 휴장)",
  "weekendNote": ("관내 주민 무료 / 관외 주민 5,000원 · 아이스링크·얼음 봅슬레이(4레인)·에어바운스 놀이터(눈썰매장은 미운영) · "
                  "올림픽 금메달리스트 원혜경 선수와 함께하는 스케이트 강습 12.28~1.22 평일 운영 · "
                  "개장식 12.25 14:00 · 네이버에서 '성북구 눈놀이터' 예약 · 최근 기온 상승으로 적설·빙질 유지가 어려워 "
                  "개장일이 12.23→12.25로 연기됐습니다 · 문의 성북구청 문화체육과 02-2241-2622 · "
                  "@@ 성북구청 공지·포스터·서울시 청년몽땅정보통 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids", "family"],
  "fee": "무료 (관내 주민) / 5,000원 (관외 주민)",
  "url": "https://www.sb.go.kr/www/selectBbsNttView.do?bbsNo=41&key=6350&nttNo=9586475",
  "image": "images/wk-99.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-100",
  "title": "광주시 워터파크 아이스링크·사계절썰매장 — 성탄절 개장 (12.25~2027.1.31)",
  "place": "경기 광주 · 광주시 워터파크 야외 시설(청석로 73)",
  "period": "2026.12.25(금) ~ 2027.1.31(일) (화~일 10:00~17:00 · 매주 월요일 휴관)",
  "weekendNote": ("아이스링크·사계절썰매장 모두 포함 · 관내 어린이 2,000원·청소년/성인 3,000원 / 관외 어린이 4,000원·청소년/성인 6,000원 "
                  "(스케이트 대여료 포함, 스케이트·안전모·장갑 미착용 시 이용 불가) · 하루 3회차(1부 10:00~12:00·2부 12:30~14:30·"
                  "3부 15:00~17:00)·회차별 200명·네이버 사전예약 80%·현장 20% · 두 자녀 이상 가족 30%·군인 10% 감면(증빙 지참) · "
                  "문의 031-797-8536 · @@ 광주시청 새소식·포스터·뉴스1 확인").replace("@@", SHORT),
  "category": "겨울축제",
  "ages": ["toddler", "kids", "family"],
  "fee": "관내 어린이 2,000원~성인 3,000원 / 관외 어린이 4,000원~성인 6,000원",
  "url": "https://www.gjcity.go.kr/portal/bbs/view.do?bIdx=349359&mId=0201010000&ptIdx=1",
  "image": "images/wk-100.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-101",
  "title": "서울역사박물관 2027 겨울방학 가족 교육 '우리 가족 박물관 여행: 별명왕, 육조거리'",
  "place": "서울 종로 · 서울역사박물관 제1학습실·전시실(5호선 광화문역 7번 출구)",
  "period": "2027.1.5(화) ~ 1.29(금) (매주 화~금 · 오전 10:00~12:00 고학년 / 오후 14:00~16:00 저학년)",
  "weekendNote": ("무료 · 회당 15가족 · 초등학생 자녀를 동반한 가족(보호자 1명 이상 필수, 미취학 아동·중고등학생 동반 불가) · "
                  "총 32회 중 1가족 1회만 신청 · 시청각 교육·전시실 활동·육조거리 입체 카드 만들기(120분) · "
                  "접수 서울시 공공서비스예약 선착순 — 1~8회차(1/5~8)는 예약마감, 9~16회차(1/12~15)는 12.29(화) 10:00 오픈, "
                  "17~24회차(1/19~22)는 1.5 10:00, 25~32회차(1/26~29)는 1.12 10:00 · 문의 서울역사박물관 교육과 02-724-0203 · "
                  "@@ 서울시 공공서비스예약·모집 공고문 확인").replace("@@", SHORT),
  "category": "전시·체험",
  "ages": ["kids"],
  "fee": "무료 (회당 15가족 사전예약)",
  "url": "https://yeyak.seoul.go.kr/web/reservation/selectReservView.do?rsv_svc_id=S261210140537110053",
  "image": "images/wk-101.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-102",
  "title": "국립항공박물관 겨울방학 체험 프로그램 — 기내훈련·조종관제·어린이공항 등 5종 (12.29~1.10 예약)",
  "place": "서울 강서 · 국립항공박물관(하늘길 177, 김포공항 옆)",
  "period": "2026.12.29(화) ~ 2027.1.10(일) (화~일 10:00~18:00 · 월요일·1.1 휴관 · 예약 12.25 09:00 오픈)",
  "weekendNote": ("전시 관람 무료 / 체험 유료 2,000~5,000원(우대 2,000~3,000원) · 어린이공항체험(만 48개월~미취학·45분·2,000원)·"
                  "기내훈련체험(초등 1학년 이상·60분·3,000원)·조종관제체험(초등 5학년 이상·55분·5,000원)·"
                  "항공레포츠체험(키 140cm 이상·5,000원)·블랙이글스 탑승체험(키 130cm 이상·현장만) · "
                  "온라인 예약은 격주 금요일 09:00 오픈, 12/25 09:00에 12.29~1.10분 접수 · 기준 미달 시 보호자 동반 입장 불가 · "
                  "2층 항공배움놀이터 무료(당일 현장 키오스크) · 문의 02-6940-3198 · @@ 국립항공박물관 누리집·공지 확인").replace("@@", SHORT),
  "category": "도서관·박물관",
  "ages": ["toddler", "kids", "family"],
  "fee": "전시 무료 / 체험 2,000~5,000원",
  "url": "https://aviation.or.kr/kor/28/expReservation/calendar?gcode=gcode2",
  "image": "images/wk-102.jpg",
  "checked": STAMP
 },
 {
  "id": "wk-103",
  "title": "국립고궁박물관 특별전 「만국박람회, 세계 앞에 선 조선과 대한제국」 (무료)",
  "place": "서울 종로 · 국립고궁박물관 2층 기획전시실1(경복궁 서편)",
  "period": "2026.12.5(토) ~ 2027.2.21(일) (09:30~17:30 · 매월 마지막 월요일 휴관 → 12/28·1/1 휴관)",
  "weekendNote": ("무료 · 1893 시카고 컬럼비아 만국박람회와 1900 파리 만국박람회 관련 기록·출품작·AI 복원 영상 등 180여 건 · "
                  "지하 1층 고궁배움터·어린이 체험 '도담터'(보호자 동반 어린이만, 예약 없음) · 전시 해설 11:00·15:00 · "
                  "초등 4~6학년 대상 '활동지와 함께 하는 전시해설' 2027.1.4~2.20(34회) · 토요일 21:00까지 연장(입장 20:30) · "
                  "12/25 정상 개관, 12/28·1/1 휴관 · @@ 국립고궁박물관 누리집·국가유산청 보도자료 확인").replace("@@", SHORT),
  "category": "도서관·박물관",
  "ages": ["kids", "family"],
  "fee": "무료",
  "url": "https://gogung.go.kr/gogung/bbs/BMSR00002/view.do?boardId=7041&menuNo=800040",
  "image": "images/wk-103.jpg",
  "checked": STAMP
 },
]
assert not any(x['id'] in byid for x in new_wk)
wk.extend(new_wk)
assert len(wk) == 83 and len({x['id'] for x in wk}) == 83 and len({x['url'] for x in wk}) == 83
out['weekend'] = wk

# ---------- weekendNote ----------
weekend_note = (
 ("%s 기준 · " % STAMP) +
 "오늘(12/25 금) 성탄절은 수원·서울·인천 대체로 맑음으로 아침 -10~-11도에서 낮 3도까지 오르고 강수확률은 하루 종일 0%입니다. "
 "오전 7시 현재 수원 0도(체감 -1도·바람 9km/h)·서울 1도(체감 -1도)·인천 1도(체감 -3도·바람 12km/h)이고, 오후에는 바람이 수원 21~27km/h·"
 "서울 18km/h·인천 23~26km/h로 강하게 불어 체감온도가 더 낮습니다. 해는 수원 07:44에 떠 17:20에 지고(서울 07:44·17:19, 인천 07:46·17:21). "
 "미세먼지는 AirKorea 12/25 07:00 실측 기준 수원 신풍동 PM10 59·PM2.5 49 '나쁨', 서울 용산구 PM10 56·PM2.5 50 '나쁨', "
 "인천 신흥 PM10 42·PM2.5 30 '보통'으로 수원·서울은 초미세먼지 농도가 높으니 외출 시 보건용 마스크를 챙기세요. "
 "이번 주말(12/26 토~12/27 일)은 영하권입니다: 수원 12/26 맑음 -13~-6도·강수확률 0%(낮 바람 17km/h) / 12/27 눈 -12~-2도·45%(낮 27%·밤 32% 눈날림), "
 "서울 12/26 맑음 -14~-7도·0%(바람 17km/h) / 12/27 눈 -11~-2도·51%(낮 30%·밤 44%), 인천 12/26 대체로 맑음 -12~-5도·0%(바람 22km/h) / "
 "12/27 눈 -10~0도·46%(낮 36%·밤 40%). 토요일은 맑지만 강한 바람에 체감온도가 더 낮고, 일요일은 눈이 내리겠으니 야외는 짧게, 실내 위주로 계획하고 "
 "해가 지기 전(17:19~17:21)에 마무리하세요. 12/28(월)도 눈날림 예보(수원 41%·서울 47%·인천 40%), 12/29~30은 맑음·구름 조금에 -8~2도, "
 "12/31(목)은 눈날림(수원 38%·서울 43%·인천 49%), 2027년 1/1(금)도 수원·인천 눈날림(41%·46%)·서울 구름 조금으로 -8~-1도입니다. "
 "**한강공원 눈썰매장(뚝섬·여의도)은 개장일이 12/31(목)로 연기된 상태**입니다(운영 12.31~2027.2.14·09:00~17:00, 잠원은 수영장 리모델링으로 미운영). "
 "이번 주말 꼭 갈 곳(12/27 마지막 날이 많은 곳): 강남아이즈 미디어 윈터페스타(삼성역, 12:00~22:00)·한강플플 크리스마스 캔디케인·"
 "2026 로맨틱한강 크리스마스 마켓(뚝섬, 13:00~21:00)·봄ON한강(여의도, 12/26~27)·한강바람축제 소망 연 만들기(여의도, 12/26~27 13:00~18:00)·"
 "스타필드 고양 별빛 소원숲(~12.27)·고양시 선인장식물원 크리스마스존(~12.27·야간 20시)·경기도어린이박물관 '안녕, 크리스마스'(12.25~27)·"
 "경기북부어린이박물관 '크리스마스가 자라는 숲'(12/26 '산타의 작은 작업실' 11:00~16:00)·스타필드 코엑스몰 크리스마스 홀리데이 마켓(~12.27)·"
 "산리오캐릭터즈 Christmas Gift Shop(~12.27)·인천아트플랫폼 그리다 크리스마스(~12.27)·용인자작나무숲 크리스마스마켓(~12.27)·"
 "송도문화마루 《목소리 음악대》(~12.27)·THE SKY184 Lighting the Sky(~12.27)·서울어린이대공원 산타마을(~12.27)·"
 "서울시립과학관 일상실험실(12/27 13:00~17:00 마지막 회차)·서울식물원 야간개장(12.24~27 18:30~20:30)·양천 비체나라 페스티벌(~2027.2.12)·"
 "마곡 위시 빌리지(~12.28), 그리고 12/25 개장한 성북 윈터 빌리지(우이천·~1.24)·광주시 워터파크 아이스링크·사계절썰매장(~1.31)도 이번 주말부터 갈 수 있습니다. "
 "12/24~27 크리스마스 연휴에는 서울랜드 크리스마스 파티(25~27 크리스마스 365타운·27일 눈썰매장 개장), 포천백운계곡 동장군축제(12.24 개막~2.9), "
 "파주 초리골 눈썰매장(12.24~2.14), 안산썰매장(12.24~2.6), 도봉 아동·청소년 윈터파크(12.24~1.31), SLP 어린이회관 눈썰매장(12.24~3.1), "
 "광화문 마켓·서울라이트 광화문·서울빛초롱축제(청계천)도 좋습니다. "
 "겨울방학 신규·추천: 성북 윈터 빌리지(12.25~1.24·관내 무료/관외 5,000원), 광주시 워터파크 아이스링크·사계절썰매장(12.25~1.31·화~일 10:00~17:00), "
 "국립항공박물관 겨울방학 체험(12.29~1.10·예약 12.25 09:00 오픈), 서울역사박물관 '우리 가족 박물관 여행: 별명왕, 육조거리'(2027.1.5~1.29·무료·9~16회차 접수 12.29 10:00), "
 "국립고궁박물관 특별전 「만국박람회, 세계 앞에 선 조선과 대한제국」(12.5~2027.2.21·무료), 광화문 역사탐험대(12.26~2.27 매주 토요일·무료), "
 "송파 하하호호 눈썰매장(12.30~1.31·무료·3~12세), 남양주 어린이비전센터 사계절썰매장(~2.28), 용인시청소년수련원 눈썰매장(~2.21), "
 "국립과천과학관 겨울방학 프로그램(크리스마스 Sci-POP 2.0 12.15~27·중력연구소 12.25~2.5 무료), 국립현대미술관 과천 어린이미술관 《오~감각미술관》(~2.21·무료). "
 "새로 추가한 일정 5건: 성북 윈터 빌리지(12.25~1.24·무료/5,000원)·광주시 워터파크 아이스링크·사계절썰매장(12.25~1.31·2,000~6,000원)·"
 "서울역사박물관 우리 가족 박물관 여행(2027.1.5~1.29·무료)·국립항공박물관 겨울방학 체험(12.29~1.10·2,000~5,000원)·"
 "국립고궁박물관 만국박람회 특별전(12.5~2027.2.21·무료). "
 "지난 일정 정리: 12/25 이전에 끝난 일정은 없어 제거 0건이며, 기존 78건 중 77건 재확인(HTTP 200 76건, wk-10은 web_fetch)·wk-26(HTTP 403)만 checked 유지 → 78건 + 신규 5건 = 83건입니다. (출처: Apple Weather · AirKorea)"
)
out['weekendNote'] = weekend_note
out['weekendUpdatedAt'] = NOWISO

summary = {
 "deals": {
  "total": 100,
  "verified": 45,
  "groups": [
   "2026-12-24 21:08 (22건: 오늘의집 17·29CM 5)",
   "2026-12-24 22:08 (23건: 오늘의집 23)"
  ],
  "kept": 45,
  "replaced": 2,
  "replacedIds": replace_ids,
  "newIds": [x['id'] for x in new_deals],
  "priceChange": 0,
  "soldOut": 0,
  "conditionFixes": 0,
  "ohouCheck": "오늘의집 40건 — sellingPrice·regularPrice·isSoldOut false·isBuyable true·goodsStatus ON_SALE·isSelling true 전건 일치",
  "29cmCheck": "29CM 5건 — 화면 표시가·정가 일치·InStock·품절 옵션 0·품절 표기 없음",
  "coupang": "대표 1건(/vp/products/6904721397) curl_cffi chrome124·chrome110 403 Access Denied → 차단 지속, 즉시 중단(쿠팡 항목 0건)",
  "expired72h": 2,
  "expired72hNote": "addedAt 72시간 규칙 — new-20261222-1·new-20261222-2(addedAt 2026-12-22 07:34, 오늘 07:34 도달)를 같은 기저귀·물티슈 카테고리 새 특가로 교체. 다음 도래: new-20261222-3(12-22 15:06 → 15:06), new-20261222-4·-5(21:09), new-20261222-6·-7(22:09).",
  "oldest": oldest[0]['id'] + ' (' + oldest[0]['addedAt'] + ')'
 },
 "lives": {
  "total": 63,
  "added": 0,
  "removed": 0,
  "addedIds": [],
  "naver": "12/25~2027-01-02 캘린더 조회(dc:6 키즈·dc:2 푸드). dc:6 키즈 신규 0건(12/25·12/26·12/30·1/1·1/2은 편성 0). dc:2 푸드 신규 21건은 전부 성인 건기식·영양제·다이어트·커피(뉴트리·뉴트리원·하루틴·헬스헬퍼·비에날몰·닥터린·CJ웰케어·유한양행·덴프스·올프로틴·달바 비거너리·에센티아팩토리 등) → 제외.",
  "kakao": "12/25~2027-01-02 조회, 신규 70건 모두 뷰티·패션·여행·테크·리빙·성인 건기식/다이어트·커피 등. 식품 카테고리 신규 16건(클렌즈주스·커피·정관장·이너뷰티티·효소·비타민·유산균·단백질쉐이크 등)은 전부 성인 건강식품 → 제외. 키즈 신규 0건('마른파이브 성인/키즈 보온내의'는 패션·'양털양말'은 리빙·'위글위글 라운지 로브'는 패션 → 제외).",
  "earliest": "12/25 10:00 네이버 쇼핑라이브(겨울 신상 칸쵸호빵) — 07:26 기준 이미 시작된 방송 0건"
 },
 "weekend": {
  "total": 83,
  "added": 5,
  "removed": 0,
  "rechecked": 77,
  "recheckFailed": ["wk-26(HTTP 403 — checked 2026-12-17 07:19 유지)"],
  "recheckedIds": sorted(rechecked),
  "addedIds": [n['id'] for n in new_wk],
  "removedIds": [],
  "updated": [
   "wk-10·wk-48: 12/26~27 기온·강수확률 예보 최신화(12/25 예보)",
   "wk-69: 한강 눈썰매장 개장일 12/31 연기·운영기간 유지 재확인"
  ]
 },
 "imagesFilled": 5
}
out['summary'] = summary

sources = """# 2026-12-25 07시(금) 파트 1 갱신 메모

## 1) 핫딜 45건 확인 · 72시간 도래 2건 교체 · 가격 변동 0건
- 대상: `checked` 2026-12-24 21:08 22건(오늘의집 17·29CM 5) + 2026-12-24 22:08 23건(오늘의집 23) = 45건.
- 오늘의집 40건: curl_cffi `chrome124` 상품 페이지 200, `sellingPrice`·`regularPrice`·`isSoldOut=false`·`isBuyable=true`·`goodsStatus: "ON_SALE"`·`isSelling: true` 전건 일치 → 유지. `checked` 2026-12-25 07:26 갱신.
- 29CM 5건: curl_cffi `chrome110` 200, 화면 표시가·정가 일치, InStock·품절 옵션 0·품절 표기 없음 → 유지.
- 쿠팡: 대표 1건(6904721397) `chrome124`·`chrome110` 403 Access Denied → 차단 지속, 즉시 중단(쿠팡 항목 0건).
- 72시간 규칙(addedAt 기준): `new-20261222-1`·`new-20261222-2`(addedAt 2026-12-22 07:34, 오늘 07:34 72시간 도달)을 같은 기저귀·물티슈 카테고리 새 특가로 교체.
  - `new-20261225-1` 베베앙 아기물티슈 [10+10팩] 프리미엄 73평량 클래스 캡형 70매 20팩 — 77,960 → 36,700원(52%), 1,400매·1매당 26원, 무료배송(제주/도서 3,000원), 평점 4.9·리뷰 20,519·구매 4위 물티슈 순위, `https://store.ohou.se/goods/2180249`, 이미지 HTTP 200·1000×1000.
  - `new-20261225-2` 킨도 오슬림 에어쿨쿨 팬티형 4단계 ~ 7단계 1BOX(4팩) — 94,000 → 66,300원(29%), 1팩당 16,575원, 무료배송(제주/도서 5,000원), 평점 4.9·리뷰 256·구매 13위, `https://store.ohou.se/goods/4331901`, 이미지 HTTP 200·1200×1200.
  - 제외 후보: 킨도 오슬림 베베가드 팬츠(`4137121`)는 이미지가 500×500으로 640px 미만이라 제외.
- 다음 72시간 도래: `new-20261222-3`(12-22 15:06 → 15:06), `new-20261222-4`·`-5`(21:09), `new-20261222-6`·`-7`(22:09).
- `checked`는 오늘 확인한 45건만 `2026-12-25 07:26`로 갱신. 나머지 55건(교체 신규 2건 포함)의 `checked`는 유지/신규.

## 2) 라이브 편성표 63건 유지 (추가 0 · 제거 0)
- 07:26 이전 방송 0건(가장 이른 방송 12/25 10:00 네이버 쇼핑라이브 '겨울 신상 칸쵸호빵').
- 네이버 캘린더(dc:6 키즈·dc:2 푸드, 12/25~2027-01-02) 신규 21건: dc:6 키즈 신규 0건, dc:2 푸드 신규 21건은 전부 성인 건기식·영양제·다이어트·커피(뉴트리·뉴트리원·하루틴·헬스헬퍼 맥스컷·비에날몰·닥터린·CJ웰케어·유한양행·덴프스·올프로틴·달바 비거너리·에센티아팩토리 등) → 제외.
- 카카오 캘린더(12/25~2027-01-02) 신규 70건: 뷰티·패션·여행·테크·리빙·성인 건기식/다이어트·커피 등. 식품 신규 16건(올가니카 클렌즈주스·미루꾸커피·정관장·오다다 이너뷰티티·생생효소·아임비타·랩노쉬 프로틴·CJ웰케어·드시모네·뉴케어·이뮨비타민·락토온·질유래유산균·플라이밀 등)은 전부 성인 건강식품 → 제외. 키즈 신규 0건.

## 3) 주말 나들이 78 → 83건 (제거 0 · 신규 5 · 재확인 77)
- 12/25 이전 종료된 일정 0건 제거.
- 재확인: 77건(공식 페이지 HTTP 200 76건 + `wk-10` web_fetch 1건) → `checked` 2026-12-25 07:26 갱신 + 근거 추가. `wk-26`(롯데타운 크리스마스 마켓)은 HTTP 403이라 `checked` 2026-12-17 07:19 유지.
- `wk-69` 한강 눈썰매장: 미래한강본부 페이지에서 개장일 12/31(목) 연기·운영 2026.12.31~2027.2.14·09:00~17:00 유지 확인.
- `wk-10`·`wk-48`: 12/26~27 기온·강수확률 예보를 12/25 예보로 최신화.
- 신규 5건(공식 페이지·기간·장소·요금·이미지 확인, `subak-hotdeal/images/` 로컬 저장):
  - wk-99 2026 성북구 겨울 눈놀이터 '성북 윈터 빌리지' (2026.12.25~2027.1.24·10:00~17:00·월 휴장·우이천 다목적광장·석계역 4번 출구·관내 무료/관외 5,000원·아이스링크·얼음 봅슬레이 4레인·에어바운스 놀이터·원혜경 선수 스케이트 강습 12.28~1.22 평일·개장일 12.23→12.25 연기) — `images/wk-99.jpg` 977×1400
  - wk-100 광주시 워터파크 아이스링크·사계절썰매장 (2026.12.25~2027.1.31·화~일 10:00~17:00 월 휴관·3회차·회차별 200명·관내 어린이 2,000원~성인 3,000원 / 관외 4,000~6,000원·스케이트 대여료 포함) — `images/wk-100.jpg` 1058×1500
  - wk-101 서울역사박물관 2027 겨울방학 가족 교육 '우리 가족 박물관 여행: 별명왕, 육조거리' (2027.1.5~1.29 화~금·오전 10:00 고학년/오후 14:00 저학년·회당 15가족·무료·초등학생 동반 가족·1~8회차 마감, 9~16회차 12.29 10:00 오픈) — `images/wk-101.jpg` 1200×675
  - wk-102 국립항공박물관 겨울방학 체험 프로그램 (2026.12.29~2027.1.10·예약 12.25 09:00 오픈·체험 2,000~5,000원·전시 무료·화~일 10:00~18:00·월·1.1 휴관) — `images/wk-102.jpg` 1600×383
  - wk-103 국립고궁박물관 특별전 「만국박람회, 세계 앞에 선 조선과 대한제국」 (2026.12.5~2027.2.21·무료·09:30~17:30·매월 마지막 월요일(12/28)·1/1 휴관) — `images/wk-103.jpg` 1000×1500
- 주말 날씨·대기질: Apple WeatherKit(수원·서울·인천, 12/25~1/3) · AirKorea 12/25 07:00 실측 기준으로 `weekendNote` 전면 갱신. 오늘 12/25 맑음 -10~3도·강수확률 0%(오전 7시 수원 0도·서울 1도·인천 1도, 오후 바람 18~27km/h), 12/26 맑음 -14~-5도, 12/27 눈 -12~0도(강수확률 45~51%), 12/28 눈날림. 미세먼지 실측 수원 신풍동 PM2.5 49·서울 용산 50 '나쁨', 인천 신흥 30 '보통'.
"""
sources = sources.replace('2026-12-25 07:26', STAMP)
out['sourcesNotes'] = sources

with open('/workspace/subak-hotdeal/work/draft_part1.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

print('saved draft_part1.json')
print('deals', len(out['deals']), 'lives', len(out['lives']), 'weekend', len(out['weekend']))
print('checked new', sum(1 for x in out['deals'] if x['checked'] == STAMP))
print('weekend checked new', sum(1 for x in out['weekend'] if x['checked'] == STAMP))
print('weekend ids tail', [x['id'] for x in out['weekend']][-8:])
