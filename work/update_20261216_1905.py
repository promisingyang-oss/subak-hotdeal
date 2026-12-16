import json, os
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
now = datetime.now(KST)
stamp = now.strftime('%Y-%m-%d %H:%M')   # 2026-12-16 19:xx
short = now.strftime('%m/%d %H:%M')

path = os.path.join(os.path.dirname(__file__), '..', 'deals.json')
d = json.load(open(path, encoding='utf-8'))

notes = {
 'https://item.gmarket.co.kr/Item?goodscode=221707680': 'G마켓 쿠폰가 11,130원·기존가 46,300원(75%) 유지·판매중·무료배송(한진)·오늘출발 마감(내일 출발)·12/18(금) 도착 89%',
 'https://store.ohou.se/goods/3217301': '오늘의집 20,160원·정가 25,000원(19%) 유지·판매중·무료배송·12/18(금) 이내 도착',
 'https://store.ohou.se/goods/3035712': '오늘의집 18,500원·정가 25,900원(28%) 유지·판매중·무료배송·12/18(금) 90%',
 'https://store.ohou.se/goods/4008768': '오늘의집 25,900원·정가 45,900원(43%) 유지·판매중·무료배송·12/18(금) 94%',
 'https://www.musinsa.com/products/5661722': '무신사 21,330원·정가 40,000원(47%) 유지·후기 4.9(68)·오늘 22시까지 결제 시 내일(목) 도착보장',
 'https://store.ohou.se/goods/4137145': '오늘의집 59,800원·정가 82,000원(27%) 유지·판매중·무료배송·12/18(금) 93%',
 'https://store.ohou.se/goods/4226936': '오늘의집 53,900원·정가 69,000원(21%) 유지·판매중·무료배송·12/18(금) 91%',
 'https://store.ohou.se/goods/4041706': '오늘의집 67,500원·정가 89,700원(24%) 유지·판매중·무료배송·지금 주문 시 내일 출발·12/18(금) 90%',
 'https://www.musinsa.com/products/5721821': '무신사 63,000원·정가 115,000원(45%) 유지·키즈 세트 1위·후기 4.9(7)',
 'https://store.ohou.se/goods/1827083': '오늘의집 13,500원·정가 29,900원(54%) 유지·판매중·무료배송·12/18(금) 93%',
 'https://www.musinsa.com/products/5484581': '무신사 12,900원·정가 21,000원(39%) 유지·후기 5.0(20)',
 'https://www.musinsa.com/products/5485430': '무신사 12,900원·정가 21,000원(39%) 유지·후기 4.8(47)',
 'https://store.ohou.se/goods/4264902': '오늘의집 28,900원·정가 42,900원(32%) 유지·판매중·무료배송·12/18(금) 이내 도착',
 'https://store.kakao.com/fraisbellon/products/88715049': '카카오톡딜 28,500원~·정가 33,000원(13%) 유지·무료배송·리뷰 28',
 'https://store.ohou.se/goods/923518': '오늘의집 52,900원·정가 120,000원(55%) 유지·판매중·무료배송·12/18(금) 이내 도착',
 'https://store.ohou.se/goods/4054654': '오늘의집 11,900원·정가 19,900원(40%) 유지·판매중·무료배송·12/18(금) 84%',
 'https://www.musinsa.com/products/5750801': '무신사 120,340원·정가 239,000원(50%) 유지·결산 빅세일',
 'https://store.ohou.se/goods/3035734': '오늘의집 24,900원·정가 49,000원(49%) 유지·판매중·무료배송·12/18(금) 95%',
 'https://store.ohou.se/goods/3618992': '오늘의집 82,000원·정가 109,000원(24%) 유지·판매중·무료배송·12/18(금) 93%',
 'https://store.ohou.se/goods/3559531': '오늘의집 13,230원·정가 23,900원(44%) 유지·판매중·무료배송·12/18(금) 93%',
 'https://store.ohou.se/goods/4153054': '오늘의집 17,000원·정가 28,000원(39%) 유지·배송 3,000원(7만원↑ 무료)·12/18(금) 88%',
 'https://store.ohou.se/goods/2667430': '오늘의집 11,800원·정가 12,800원(7%) 유지·무료배송·12/21(월) 99%',
 'https://www.29cm.co.kr/products/4369348': '29CM 42,900원·정가 50,900원(16%) 유지·리뷰 16·배송비 3,000원(7만원↑ 무료)·12/23 이내 배송 시작',
 'https://www.29cm.co.kr/products/4132936': '29CM 19,800원·정가 23,900원(17%) 유지·리뷰 229·12/23 이내 배송 시작',
 'https://www.29cm.co.kr/products/4369343': '29CM 26,900원·정가 32,900원(18%) 유지·리뷰 20·12/18 이내 배송 시작',
 'https://store.ohou.se/goods/3449050': '오늘의집 17,900원·정가 22,200원(19%) 유지·판매중·무료배송·12/18(금) 이내 도착',
 'https://store.ohou.se/goods/3725391': '오늘의집 19,900원·정가 43,800원(54%) 유지·무료배송·12/21(월) 99%',
 'https://store.ohou.se/goods/3808163': '오늘의집 17,900원·정가 25,700원(30%) 유지·무료배송·12/18(금) 이내 도착',
}

target = '2026-12-16 17:08'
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
    x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + short + ' 재확인(' + notes[u] + ')' + ' → 유지'
    x['checked'] = stamp
    updated += 1

# 라이브: 이미 시작한 19:00 방송 제거
started = {'lv-20261216-10', 'lv-20261216-104'}
before = len(d['lives'])
d['lives'] = [l for l in d['lives'] if l['id'] not in started]
removed = before - len(d['lives'])

# 라이브: 카카오 12/17 20:00 땡이아빠 땡마켓(한라봉) 보충
new_live = {
 "id": "lv-20261217-63102",
 "date": "2026-12-17",
 "time": "20:00",
 "platform": "카카오 쇼핑라이브",
 "title": "[첫출하] 써니트 한라봉 중과 맛없으면 반품! 만원대",
 "tag": "황금향 증정 추첨 · 4만원↑ 3,000원 쿠폰",
 "note": "제주 하우스 만감류 5종(한라봉·천혜향·홍매향·황금향·레드향) 골라담기 · 1.5kg 중과 13,900원 / 2.5kg 중과 18,900원 / 2.5kg 특과 22,900원 · 맛없으면 무료반품 · 전 옵션 무료배송",
 "url": "https://shoppinglive.kakao.com/live/63102",
 "image": ""
}
if not any(l['id'] == new_live['id'] for l in d['lives']):
    d['lives'].append(new_live)
    d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

now_iso = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
d['updatedAt'] = now_iso

json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('stamp', stamp)
print('updated', updated, 'missing', missing)
print('lives removed', removed, 'now', len(d['lives']))
print('deals', len(d['deals']))
