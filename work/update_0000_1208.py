#!/usr/bin/env python3
# 2026-12-08 00:00 회차 업데이트 (자정 순환) — 확인 24건 + 교체 1건(물티슈) + 라이브 보충 8건
import json, shutil, datetime

P = 'deals.json'
shutil.copy(P, 'work/deals.backup.0000_1208.json')
d = json.load(open(P, encoding='utf-8'))
deals = d['deals']

now = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)
now_s = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
now_hm = now.strftime('%H:%M')
stamp = now.strftime('%Y-%m-%d')            # 2026-12-08

by_id = {x['id']: x for x in deals}

# ---------------------------------------------------------------- 확인한 24건
# (checked 시각은 실제 확인 순서대로 분 단위 기록)
checked = {
 'new-20261129-30': '00:03',
 'new-20261203-02': '00:04',
 'ggomayongpum-02': '00:05',
 'cm29-02': '00:06',
 'new-20261204-01': '00:06',
 'new-20261130-12': '00:07',
 'new-20261129-12': '00:07',
 'new-20261207-1': '00:08',
 'new-20261129-02': '00:08',
 'new-20261129-06': '00:09',
 'new-20261129-05': '00:09',
 'new-20261129-28': '00:09',
 'new-20261129-20': '00:10',
 'new-20261129-19': '00:10',
 'new-20261201-10': '00:10',
 'cm29-06': '00:11',
 'new-20261202-08': '00:11',
 'cm29-10': '00:11',
 'cm29-07': '00:11',
 'coupang-new-02': '00:12',
 'ggomaggokka-01': '00:13',
 'new-20261129-08': '00:13',
 'new-20261202-07': '00:14',
 'new-20261202-03': '00:14',
}

# 배송 문구 정정 (지난 날짜 → 오늘 확인한 실제 표기)
cond_fix = {
 'ggomayongpum-02': '무료배송 · 대형(L) 128매(1매당 234원) · 내일(수) 12/9 도착',
 'new-20261130-12': '무료배송 · 4팩(1박스) · 내일(수) 12/9 이내 도착',
 'new-20261201-10': '무료배송 · 정가 45,000원 · 내일(수) 12/9 이내 도착',
 'coupang-new-02': '쿠폰할인가 · 무료배송 · 10g당 635원 · 내일(수) 12/9 도착',
 'ggomaggokka-01': '무료배송 · 점퍼+가방 세트 · 모레(목) 12/10 도착 예정',
 'new-20261129-08': '로켓배송 · 19,800원 이상 무료배송 · 100g 10개 · 내일(수) 12/9 도착',
 'new-20261202-07': '정가 16,900원 · 내일(수) 12/9 도착 · 타임딜 13시간 남음',
 'new-20261202-03': '기모 상하복 · 5~6세 · 내일(수) 12/9 도착',
 'new-20261203-02': '무료배송 · 3kg 1박스(소과·15brix) · 단 5개 남음 · 타임딜 11시간 남음 · 금요일 12/11 도착 예정',
 'new-20261129-12': '무료배송 · 5kg · 12/11(금) 출발 예정 · 12/12(토) 도착 80%',
 'new-20261207-1': '무료배송 · 6팩(사이즈 선택) · 12/10(목) 이내 도착 94%',
 'new-20261129-06': '배송비 3,000원 · 30,000원 이상 구매 시 무료 · 12/10(목) 이내 도착 99%',
 'new-20261129-20': '무료배송 · 제주 배송 불가 · 12/10(목) 이내 도착 88%',
 'new-20261129-19': '무료배송 · KC 인증 R-R-HU1-HWN-100 · 특가 · 12/10(목) 이내 도착 93%',
 'new-20261129-02': '무료배송 · 82gsm 70매 20팩 · 12/10(목) 이내 도착 86%',
 'new-20261129-28': '무료배송 · 345ml 24캔 · 12/10(목) 이내 도착 92%',
 'new-20261204-01': '무료배송 · 정가 89,700원 · 800g × 3캔 · 12/10(목) 이내 도착 90%',
 'new-20261129-30': '무료배송 · 1BOX 3팩 · 12/10(목) 이내 도착 95%',
 'new-20261129-05': '무료배송 · 800g 3캔 · 내일(수) 12/9 이내 도착',
}

# 재확인 메모 (sourceNote 뒤에 덧붙임)
memo = {
 'new-20261129-30': '43,500원·36%(68,000원) 유지 · 리뷰 1,192 · 12/10(목) 이내 95%',
 'new-20261203-02': '9,900원·66%(29,900원) 유지 · 단 5개 남음 · 상품평 328 · 타임딜 11시간 · 12/11(금) 도착',
 'ggomayongpum-02': '29,990원·28%(41,900원) 유지 · 1개당 234원 · 상품평 9,630 · 내일(수) 12/9 도착',
 'cm29-02': '26,900원·18%(32,900원) 유지 · 리뷰 10',
 'new-20261204-01': '67,500원·24%(89,700원) 유지 · 12/10(목) 90%',
 'new-20261130-12': '47,900원·36%(76,000원) 유지 · 내일(수) 이내',
 'new-20261129-12': '12,950원(15,600원·G마켓 표기 16%) 유지 · 12/11(금) 출발·12/12(토) 80%',
 'new-20261207-1': '53,900원·21%(69,000원) 유지 · 리뷰 926 · 12/10(목) 94%',
 'new-20261129-02': '41,800원·47%(79,800원) 유지 · 리뷰 4,817 · 12/10(목) 86%',
 'new-20261129-06': '5,200원·20%(6,500원) 유지 · 12/10(목) 99%',
 'new-20261129-05': '108,900원·12%(125,000원) 유지 · 내일(수) 이내',
 'new-20261129-28': '12,900원·35%(20,000원) 유지 · 리뷰 9,668 · 12/10(목) 92%',
 'new-20261129-20': '21,900원·21%(27,900원) 유지 · 12/10(목) 88%',
 'new-20261129-19': '24,900원·49%(49,000원) 유지 · 12/10(목) 93%',
 'new-20261201-10': '23,900원·46%(45,000원) 유지 · 내일(수) 이내',
 'cm29-06': '19,800원·17%(23,900원) 유지 · 리뷰 206',
 'new-20261202-08': '25,420원·49%(49,800원) 유지',
 'cm29-10': '23,800원 유지(할인 표기 없음) · 리뷰 106',
 'cm29-07': '42,900원·16%(50,900원) 유지',
 'coupang-new-02': '22,860원·54%(와우쿠폰가, 일반 25,550원·49%) 유지 · 상품평 6,771 · 내일(수) 12/9',
 'ggomaggokka-01': '41,350원·78%(189,900원) 유지 · 상품평 31 · 모레(목) 12/10',
 'new-20261129-08': '16,000원·37%(25,600원) 유지 · 상품평 1,992 · 내일(수) 12/9',
 'new-20261202-07': '11,300원·33%(16,900원) 유지(타임딜 13시간) · 상품평 642 · 내일(수) 12/9',
 'new-20261202-03': '11,900원·48%(22,900원) 유지 · 상품평 364 · 내일(수) 12/9',
}

for i, hm in checked.items():
    it = by_id[i]
    it['checked'] = f'{stamp} {hm}'
    if i in cond_fix:
        it['condition'] = cond_fix[i]
    sn = it.get('sourceNote') or ''
    it['sourceNote'] = (sn + f' · 2026-12-08 {hm} 재확인(' + memo[i] + ')') if sn else f'2026-12-08 {hm} 재확인(' + memo[i] + ')'

# ---------------------------------------------------------------- 교체 1건
# new-20261130-19 시그니앙75 오션 물티슈: 16,500원(36%) → 23,770원(7%) 인상 → 기저귀·물티슈 새 특가로 교체
old = by_id['new-20261130-19']
deals.remove(old)

new_item = {
 'id': 'new-20261208-1',
 'name': '킨도 뉴올데이 팬티형 4단계 ~ 6단계 1BOX(4팩)',
 'brand': '킨도',
 'price': 59800,
 'was': 82000,
 'disc': 27,
 'unitLabel': '1팩당',
 'unitValue': 14950,
 'unitBase': 4,
 'unitWord': '팩',
 'badges': ['무료배송'],
 'condition': '무료배송 · 1BOX 4팩 · 12/10(목) 이내 도착 93%',
 'source': '오늘의집',
 'sourceNote': f'27% 특가 59,800원(정가 82,000원) · 무료배송 · 리뷰 438 · 일회용기저귀 랭킹 4위 · 2026-12-08 {now_hm} 확인',
 'checked': f'{stamp} {now_hm}',
 'url': 'https://store.ohou.se/goods/4137145',
 'refUrl': '',
 'note': '팬티형 4~6단계 4팩 박스. 82,000원 → 59,800원(27%), 1팩당 14,950원. 교체사유: 시그니앙75 오션 아기물티슈가 16,500원(36%) → 23,770원(7%)으로 7,270원 인상.',
 'ages': ['infant', 'toddler'],
 'cat': '기저귀·물티슈',
 'emoji': '🧷',
 'image': 'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-538769653108800.jpg?w=1200',
 'addedAt': now_s,
}
deals.insert(0, new_item)

# ---------------------------------------------------------------- 라이브 보충
lives = d['lives']
have = {(x['date'], x['time'], x['title']) for x in lives}

new_lives = [
 {'id': 'lv-20261214-1', 'date': '2026-12-14', 'time': '10:00', 'platform': '네이버 쇼핑라이브',
  'title': '밤부베베 2026 마지막 메가세일 LIVE🎉', 'tag': '',
  'note': '[밤부베베] 시그니처 엠보손수건_마이펫 6장 27,000원 → 23,000원(14%) · 배송비 3,000원',
  'url': 'https://shoppinglive.naver.com/livebridge/2088552',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDRfMTY1/MDAxNzk2MzU5NjAzODcz.wHELyEaMnNXwWwmu6Wrlqr8v6Vx_DYT7ycATTUlU4iog.IRepWGOSM3iJOW26rz_cgphZlbKfHodOpuIaaJdO9kcg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261214-2', 'date': '2026-12-14', 'time': '10:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] 더블하트 홀리데이+세일 선물 대방출 LIVE🎄', 'tag': '💛라이브 15% 쿠폰',
  'note': '더블하트 모유실감 3세대 젖꼭지 SS-3L(4개입) 45,200원 → 34,000원(24%) · 배송비 3,000원',
  'url': 'https://shoppinglive.naver.com/livebridge/2095873',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMjVfMTM5/MDAxNzk1NTk4NTQxMDQy.h1Y2Bgu2-ulQKat-JOEoRKcDYWBhBqrHfP0-fPbO9VEg.jrR_x-KgXbBQyhhwBrhf9asBbT6uh6jC97IFvWjkQ0Ig.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261214-3', 'date': '2026-12-14', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] 드롬팔스 키즈백팩·미니백 최대 30% 할인', 'tag': '알림받기 10명',
  'note': '드롬팔스 키즈백팩(유아가방·책가방) 116,000원 · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2084188',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDdfNDc/MDAxNzk2NjEzNjI1MjA1.1EjvexNtBEjT21SatAkL7Eimix-d-BROS2-HU-03bH4g.FvPrAB8PXsCHLTcnJi-O68hnNsE3xUCTa3-CioJY1Akg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261214-4', 'date': '2026-12-14', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] 올해 마지막 쇼핑 찬스 LIVE🎉', 'tag': '단독구성✨',
  'note': '[모윰] 이유식 올인원 세트(5구 흡착식판+흡착볼+스타터 스푼포크 세트+양손 유아컵) 판매예정 · 배송비 3,000원',
  'url': 'https://shoppinglive.naver.com/livebridge/2085013',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMTBfMjQ5/MDAxNzk0Mjg3MDU2NzYx.NpKqcyzQv0sVdmsmZ-WbEAAuAWh4ubF3u8KhROgH7d8g.K6IXgfLHK6dL7GtyJPC0tzUpVyaDtRQ8k8KsVwvtyqgg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261214-5', 'date': '2026-12-14', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍데이즈] 🏆엄빠감사제 라이브 1부🏆', 'tag': '📢전 제품 최대 70% 특가',
  'note': '프랭클린 바스앤샴푸 500ml(신생아 바디워시) 36,000원 → 21,900원(39%) · 배송비 3,000원',
  'url': 'https://shoppinglive.naver.com/livebridge/2095125',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDRfNjMg/MDAxNzk2MzY5MTAzOTM4.Aw7HIFmXch10pQf1U0E9CK3QvC6cvq8M0w-aQ8upM3Mg.LD-WluTV3XKZMSYSIjHkMIf2qk59ikaStotfT2_8T8Ag.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261214-6', 'date': '2026-12-14', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': 'MLB키즈 홀리데이 스페셜 기프트 LIVE', 'tag': '',
  'note': '[MLB 키즈] 스포티브 시그니처 구스 롱다운 359,000원 → 341,050원(5%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2115154',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMjdfMjQx/MDAxNzk1NzYzNDIxMDQy.H23jT1kWPkuwwAGQyPMZWV8GWJMAfAWPQ6PavBCayP4g.V82zvLrSs0sEhGNNdjLckl5spBr0HBBJERX9oGY8Uk8g.PNG/image.png?type=w600_q90'},
 {'id': 'lv-20261214-7', 'date': '2026-12-14', 'time': '20:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍]🎈몰텍스 친환경 기저귀연구소 2026.12월🎈', 'tag': '',
  'note': '몰텍스 밴드형 통잠 친환경 기저귀 6단계 84매 105,600원 → 84,480원(20%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2101128',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMTZfMTE4/MDAxNzk0Nzk2MzMwMDIy.ONskFQfuPEbNf9YHNRp_tkMKpeQ3IzPGSrxcqdXC5PUg.nMADvH9n-o7Xrino5OsWWOK40ky0nach4nteV8ozjjsg.JPEG/image.jpg?type=w600_q90'},
 {'id': 'lv-20261213-2', 'date': '2026-12-13', 'time': '11:30', 'platform': '카카오 쇼핑라이브',
  'title': '국민 육아용품 헤이홈 홈캠 마지막 라이브 단독 최저가', 'tag': '최저가 + 스탠드거치대 증정',
  'note': '헤이홈 2세대 신형 스마트 홈카메라(가정용 홈CCTV·육아용) · 혜택가 공개 예정',
  'url': 'https://shoppinglive.kakao.com/live/62491', 'image': ''},
]

added = 0
for lv in new_lives:
    if (lv['date'], lv['time'], lv['title']) not in have:
        lives.append(lv)
        added += 1

lives.sort(key=lambda x: (x['date'], x['time']))
d['lives'] = lives
d['updatedAt'] = now_s

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('updatedAt', now_s)
print('deals', len(deals), 'lives', len(lives), 'added lives', added)
ids = [x['id'] for x in deals]
print('dup ids', len(ids) - len(set(ids)))
print('new item', new_item['id'], new_item['price'], new_item['disc'])
