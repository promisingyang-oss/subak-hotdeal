import json, os
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
now = datetime.now(KST)
stamp = now.strftime('%Y-%m-%d %H:%M')          # e.g. 2026-12-15 15:12
iso = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
short = now.strftime('%m/%d %H:%M')             # 12/15 15:12

path = os.path.join(os.path.dirname(__file__), '..', 'deals.json')
d = json.load(open(path, encoding='utf-8'))

notes = {
 'https://item.gmarket.co.kr/Item?goodscode=221707680': 'G마켓 11,130원 쿠폰가·기존가 46,300원(표기 75%) 유지·품절 아님·무료배송(한진)·오늘출발 마감(내일출발)·12/17(목) 89%',
 'https://store.ohou.se/goods/3217301': '오늘의집 20,160원·정가 25,000원(19%) 유지·품절 아님·무료배송·12/17(목) 이내 도착',
 'https://store.ohou.se/goods/3035712': '오늘의집 18,500원·정가 25,900원(28%) 유지·품절 아님·무료배송·12/17(목) 90%',
 'https://store.ohou.se/goods/4008768': '오늘의집 25,900원·정가 45,900원(43%) 유지·품절 아님·무료배송·12/17(목) 94%',
 'https://www.musinsa.com/products/5661722': '무신사 21,330원·정가 40,000원(47%) 유지·결산 빅세일·후기 4.9(68)·오늘 22시까지 결제 시 내일(수) 도착보장',
 'https://store.ohou.se/goods/4137145': '오늘의집 59,800원·정가 82,000원(27%) 유지·품절 아님·무료배송·12/17(목) 93%',
 'https://store.ohou.se/goods/4226936': '오늘의집 53,900원·정가 69,000원(21%) 유지·품절 아님·무료배송·12/17(목) 91%',
 'https://store.ohou.se/goods/4041706': '오늘의집 67,500원·정가 89,700원(24%) 유지·품절 아님·무료배송·17:00 결제 시 오늘 출발·12/17(목) 90%',
 'https://www.musinsa.com/products/5721821': '무신사 63,000원·정가 115,000원(45%) 유지·결산 빅세일·키즈 세트 1위',
 'https://store.ohou.se/goods/1827083': '오늘의집 13,500원·정가 29,900원(54%) 유지·품절 아님·무료배송·12/17(목) 93%',
 'https://www.musinsa.com/products/5484581': '무신사 12,900원·정가 21,000원(39%) 유지·재고 있음·후기 5.0(20)',
 'https://www.musinsa.com/products/5485430': '무신사 12,900원·정가 21,000원(39%) 유지·재고 있음·후기 4.8(47)',
 'https://store.ohou.se/goods/4264902': '오늘의집 28,900원·정가 42,900원(32%) 유지·판매중·무료배송·12/17(목) 이내',
 'https://store.kakao.com/fraisbellon/products/88715049': '카카오톡딜 28,500원~·정가 33,000원(13%) 유지·무료배송·리뷰 28',
 'https://store.ohou.se/goods/4137156': '오늘의집 43,500원·정가 68,000원(36%) 유지·품절 아님·무료배송·12/17(목) 95%',
 'https://store.ohou.se/goods/4054654': '오늘의집 11,900원·정가 19,900원(40%) 유지·품절 아님·무료배송·12/17(목) 84%',
 'https://www.musinsa.com/products/5750801': '무신사 120,340원·정가 239,000원(50%) 유지·재고 있음',
 'https://store.ohou.se/goods/3035734': '오늘의집 24,900원·정가 49,000원(49%) 유지·품절 아님·무료배송·12/17(목) 95%',
 'https://store.ohou.se/goods/3618992': '오늘의집 82,000원·정가 109,000원(24%) 유지·품절 아님·무료배송·12/17(목) 93%',
 'https://store.ohou.se/goods/3559531': '오늘의집 13,230원·정가 23,900원(44%) 유지·품절 아님·무료배송·12/17(목) 93%',
 'https://store.ohou.se/goods/4153054': '오늘의집 17,000원·정가 28,000원(39%) 유지·배송 3,000원(7만원↑ 무료)·12/17(목) 88%',
 'https://store.ohou.se/goods/2667430': '오늘의집 11,800원·정가 12,800원(7%) 유지·무료배송·12/18(금) 99%',
 'https://www.29cm.co.kr/products/4369348': '29CM 42,900원·정가 50,900원(16%) 유지·리뷰 15·12/23 이내 배송 시작',
 'https://www.29cm.co.kr/products/4132936': '29CM 19,800원·정가 23,900원(17%) 유지·리뷰 226·12/23 이내 배송 시작',
 'https://www.29cm.co.kr/products/4369343': '29CM 26,900원·정가 32,900원(18%) 유지·리뷰 20',
 'https://store.ohou.se/goods/3449050': '오늘의집 17,900원·정가 22,200원(19%) 유지·품절 아님·12/17(목) 이내',
 'https://store.ohou.se/goods/3725391': '오늘의집 19,900원·정가 43,800원(54%) 유지·무료배송·12/18(금) 99%',
 'https://store.ohou.se/goods/3808163': '오늘의집 17,900원·정가 25,700원(30%) 유지·무료배송·내일(수) 이내 도착',
}

target = '2026-12-15 13:10'
updated = 0
missing = []
for x in d['deals']:
    if x.get('checked') != target:
        continue
    if x['source'] == '쿠팡':
        continue
    u = x['url']
    if u not in notes:
        missing.append(u)
        continue
    x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + short + ' 재확인(' + notes[u] + ')'
    x['checked'] = stamp
    updated += 1

print('updated', updated, 'missing', missing)

# 라이브: 12/16 19:00 이랜드 방송 제목을 캘린더 현재 표기로 맞춤
for lv in d['lives']:
    if lv['id'] == 'lv-20261216-104':
        lv['title'] = '[크리스마스 선물 준비] 연합 라이브'

new_lives = [
 {"id": "lv-20261216-303", "date": "2026-12-16", "time": "10:00", "platform": "네이버 쇼핑라이브",
  "title": "산타도 탐내는 연말 선물🎅🎁 | 비타바움 홀리데이 LIVE",
  "tag": "비타바움 최대 40% OFF",
  "note": "비타바움 어린이 액상 멀티비타민키즈(30개입) · 판매 예정",
  "url": "https://shoppinglive.naver.com/livebridge/2119155",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTBfMTI4/MDAxNzk2ODY5NDAyOTU5.4vqKtzdI3UfHeeOYNh7aZ1DcT1m6bDHKl1y-uZVaMz4g.OtVEruTDgg93I0PPN-o3J0gbRuDEnlvZNUkF4uhWfLsg.JPEG/image.jpg?type=w600_q90"},
 {"id": "lv-20261216-304", "date": "2026-12-16", "time": "10:00", "platform": "네이버 쇼핑라이브",
  "title": "✨[연말 특집]12월 단 한번 미니막스 특가✨",
  "tag": "단 60분, 미니막스 특가 & 증정",
  "note": "동아제약 미니막스 멀티비타민·칼슘비타민D 세트 73,000원 → 48,900원(33%) · 무료배송",
  "url": "https://shoppinglive.naver.com/livebridge/2125453",
  "image": "https://g-selected.pstatic.net/MjAyNjA1MDhfMTQ2/MDAxNzc4MjE4NzA2MjQ4.rVdUb9tpptzN_yGfSWg7Oaf6j6-tAF7V0mbDjy1kqQAg.OMnRjuQNm-RjULN1VN0zWwUA3YkeHFF3H5N5JE_uErog.JPEG/image.jpg?type=w600_q90"},
 {"id": "lv-20261217-301", "date": "2026-12-17", "time": "10:30", "platform": "네이버 쇼핑라이브",
  "title": "[크리스마스 D-8] 최대 50% 할인+사은품 증정+7% 적립까지🎉",
  "tag": "코코지하우스 · 판매 예정",
  "note": "[라이브 전용] 코코지 하우스와 퍼펙트 패키지 · 가격 방송 중 공개",
  "url": "https://shoppinglive.naver.com/livebridge/2087309",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTRfMjY1/MDAxNzk3MjM1NDAwMDEz.ggu82lM0gXOvSB4ofojKdaFeOH9yltBkFX1BzDQZEXUg.xUn2gMN8_lvhq5gt7g12A4no-M3KkM_JujZiQTSnNWEg.PNG/image.png?type=w600_q90"},
 {"id": "lv-20261217-302", "date": "2026-12-17", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "[키즈마일] 품절대란 퍼기 큐피드 쪽쪽이 특가 LIVE",
  "tag": "키즈마일 · 판매 예정",
  "note": "퍼기 큐피드 하트 야광 쪽쪽이 3종 실리콘 공갈 노리개 1단계 스타트키트(케이스 포함) · 배송 3,000원",
  "url": "https://shoppinglive.naver.com/livebridge/2088966",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTRfMTE4/MDAxNzk3MjIzNjgxMTkw.DVg0_aA8n__xoc3t_E47iQEiEZDEVmB3akwreFnRd-8g.I5ZAY1g8jGbxefOCWNHwM0nyP6ypYQUmZMnA_aUWruog.JPEG/image.jpg?type=w600_q90"},
 {"id": "lv-20261217-303", "date": "2026-12-17", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "[퓨어닷X홀리데이+세일] 미리 크리스마스! 연말 결산 빅세일🎉",
  "tag": "쁘띠엘린 · 구매인증 이벤트",
  "note": "퓨어닷 스마트 아기수전 아기비데 워터탭 12개월세트 67,000원 → 41,900원(37%) · 무료배송",
  "url": "https://shoppinglive.naver.com/livebridge/2090005",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTRfMTIy/MDAxNzk3MjI4MDYxMTIw._Ky3YkOGRSvCdjsSrONf8q26AHrZXyRGnXsIC2G8k_Ag.OCA-_nCUi6IS2GN70r-3BGgmFJRsCS1qXAhee6TzWewg.JPEG/image.jpg?type=w600_q90"},
]
ids = {lv['id'] for lv in d['lives']}
urls = {(lv['date'], lv['title']) for lv in d['lives']}
added = 0
for lv in new_lives:
    if lv['id'] in ids:
        continue
    d['lives'].append(lv)
    added += 1
d['lives'].sort(key=lambda x: (x['date'], x['time']))
print('lives added', added, 'total', len(d['lives']))

d['updatedAt'] = iso
json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updatedAt', iso)
