import json, os
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
now = datetime.now(KST)
stamp = now.strftime('%Y-%m-%d %H:%M')
short = now.strftime('%m/%d %H:%M')

path = os.path.join(os.path.dirname(__file__), '..', 'deals.json')
d = json.load(open(path, encoding='utf-8'))

notes = {
 'https://www.musinsa.com/products/5734671': '무신사 28,320원·정가 59,000원(52%) 유지·후기 4.3(4)·판매중',
 'https://www.musinsa.com/products/7216346': '무신사 8,030원·정가 29,900원(73%) 유지·후기 5.0(5)·판매중',
 'https://www.musinsa.com/products/5502210': '무신사 19,470원·정가 99,900원(81%) 유지·후기 5.0(10)·판매중',
 'https://www.musinsa.com/products/7523650': '무신사 34,320원·정가 79,000원(57%) 유지·후기 5.0(6)·판매중',
 'https://store.ohou.se/goods/2431516': '오늘의집 8,900원·정가 28,800원(69%) 유지·무료배송·12/18(금) 90%',
 'https://store.ohou.se/goods/2067772': '오늘의집 14,500원·정가 41,000원(64%) 유지·배송 3,000원(3만원↑ 무료)·12/18(금) 97%',
 'https://store.ohou.se/goods/4018472': '오늘의집 11,490원·정가 29,900원(61%) 유지·무료배송·12/18(금) 96%',
 'https://store.ohou.se/goods/4230690': '오늘의집 10,900원·정가 15,000원(27%) 유지·무료배송·12/18(금) 이내',
 'https://store.ohou.se/goods/3797088': '오늘의집 23,900원·정가 45,000원(46%) 유지·무료배송·12/18(금) 이내',
 'https://store.ohou.se/goods/1512647': '오늘의집 16,490원·정가 32,900원(49%) 유지·무료배송·12/18(금) 이내',
 'https://store.ohou.se/goods/4233225': '오늘의집 47,900원·정가 76,000원(36%) 유지·무료배송·내일 출발',
 'https://store.ohou.se/goods/491729': '오늘의집 21,900원·정가 27,900원(21%) 유지·무료배송·12/18(금) 84%',
 'https://store.ohou.se/goods/3477564': '오늘의집 5,200원·정가 6,500원(20%) 유지·배송 3,000원(3만원↑ 무료)·12/18(금) 99%',
 'https://store.ohou.se/goods/3795247': '오늘의집 108,900원·정가 125,000원(12%) 유지·무료배송·내일 출발',
 'https://store.ohou.se/goods/3827559': '오늘의집 41,800원·정가 79,800원(47%) 유지·무료배송·12/18(금) 87%',
 'https://store.ohou.se/goods/3390577': '오늘의집 13,000원·정가 16,200원(19%) 유지·무료배송·12/22(화) 92%',
 'https://store.ohou.se/goods/3218279': '오늘의집 11,900원·정가 16,500원(27%) 유지·배송 3,500원 선결제·12/18(금) 99%',
 'https://store.ohou.se/goods/4101730': '오늘의집 33,900원·정가 79,200원(57%) 유지·무료배송·12/18(금) 94%',
 'https://store.ohou.se/goods/2180249': '오늘의집 36,700원·정가 77,960원(52%) 유지·무료배송·12/18(금) 92%',
 'https://store.ohou.se/goods/4169247': '오늘의집 24,900원·정가 37,800원(34%) 유지·무료배송·12/18(금) 80%',
 'https://store.ohou.se/goods/2033085': '오늘의집 14,900원·정가 25,800원(42%) 유지·배송 3,000원(4만원↑ 무료)·12/18(금) 99%',
 'https://store.ohou.se/goods/4227549': '오늘의집 123,440원·정가 174,000원(29%) 유지·무료배송·내일 출발',
 'https://store.ohou.se/goods/3155496': '오늘의집 26,900원·정가 33,900원(20%) 유지·무료배송·12/18(금) 99%',
 'https://store.ohou.se/goods/3858894': '오늘의집 19,390원·정가 27,900원(30%) 유지·무료배송·12/21(월) 91%',
 'https://store.ohou.se/goods/4101909': '오늘의집 25,900원·정가 41,160원(37%) 유지·무료배송·12/18(금) 94%',
 'https://store.ohou.se/goods/868752': '오늘의집 12,360원·정가 28,720원(56%) 유지·무료배송·12/18(금) 90%',
 'https://store.ohou.se/goods/1478671': '오늘의집 34,900원·정가 50,900원(31%) 유지·무료배송·12/18(금) 이내',
 'https://item.gmarket.co.kr/Item?goodscode=4522060131': 'G마켓 12,320원·기존가 17,600원(30%) 유지·배송 3,000원(3만원↑ 무료)·내일 12/17 출발',
 'https://item.gmarket.co.kr/Item?goodscode=4754696210': 'G마켓 24,510원 쿠폰가·기존가 25,800원(5%) 유지·무료배송(CJ)',
 'https://item.gmarket.co.kr/Item?goodscode=4205519091': 'G마켓 19,350원 쿠폰가·기존가 26,500원(26%) 유지·무료배송(한진)·12/19(토) 90%',
 'https://item.gmarket.co.kr/Item?goodscode=1521897344': 'G마켓 11,610원 쿠폰가·기존가 14,500원(19%) 유지·무료배송(CJ)·12/18(금) 97%',
 'https://item.gmarket.co.kr/Item?goodscode=4758642974': 'G마켓 11,290원 쿠폰가·기존가 14,100원(19%) 유지·12/18(금) 출발',
 'https://item.gmarket.co.kr/Item?goodscode=4681511206': 'G마켓 16,630원·기존가 28,180원(40%) 유지·배송 3,000원(10만원↑ 무료)',
 'https://item.gmarket.co.kr/Item?goodscode=4272640284': 'G마켓 9,890원 쿠폰가·기존가 11,900원(16%) 유지·무료배송·12/21(월) 출발',
}

target = '2026-12-16 18:07'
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

# 라이브: 이미 시작한 20:00 방송 제거
started = {'lv-20261216-63052'}
before = len(d['lives'])
d['lives'] = [l for l in d['lives'] if l['id'] not in started]
removed = before - len(d['lives'])

new_lives = [
 {
  "id": "lv-20261222-2089879",
  "date": "2026-12-22",
  "time": "10:00",
  "platform": "네이버 쇼핑라이브",
  "title": "밤부베베 2026 클리어런스 마지막 LIVE",
  "tag": "22% 할인 · 배송 3,000원",
  "note": "밤부베베 시그니처 엠보손수건 마이펫 6장 27,000원 → 21,000원(22%) 외 클리어런스 · 배송비 3,000원",
  "url": "https://shoppinglive.naver.com/livebridge/2089879",
  "image": ""
 },
 {
  "id": "lv-20261222-2094033",
  "date": "2026-12-22",
  "time": "12:00",
  "platform": "네이버 쇼핑라이브",
  "title": "[블루밍] 꼬박꼬밥 올해 마지막 특가 라이브",
  "tag": "연말 마지막 특가",
  "note": "네이버 쇼핑라이브 푸드 카테고리 예고 · 올해 마지막 특가 라이브(상품 구성·혜택은 방송에서 공개)",
  "url": "https://shoppinglive.naver.com/livebridge/2094033",
  "image": ""
 },
 {
  "id": "lv-20261221-2131127",
  "date": "2026-12-21",
  "time": "11:00",
  "platform": "네이버 쇼핑라이브",
  "title": "크림하우스 더블 사이드 출시! 더 깔끔한 시공매트 특가전",
  "tag": "1만원 쿠폰 · 라이브 단독특가",
  "note": "크림하우스 전문시공 매직퍼즐매트 · 라이브 단독특가 최다혜택 · 배송비 5,000원 · 상품가는 방송에서 공개",
  "url": "https://shoppinglive.naver.com/livebridge/2131127",
  "image": ""
 },
]
added = 0
for nl in new_lives:
    if not any(l['id'] == nl['id'] for l in d['lives']):
        d['lives'].append(nl)
        added += 1
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

d['updatedAt'] = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('stamp', stamp)
print('updated', updated, 'missing', missing)
print('lives removed', removed, 'added', added, 'now', len(d['lives']))
print('deals', len(d['deals']))
