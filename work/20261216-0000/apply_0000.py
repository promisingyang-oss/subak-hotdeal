#!/usr/bin/env python3
# 2026-12-16 00:00 (자정) 순환 갱신 — 비쿠팡 34건 확인, 자정 쿠폰 종료로 인상 2건 교체, 라이브 12건 보충
import json, shutil, copy, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, '..', '..', 'deals.json')
CHECKED = '2026-12-16 00:12'
UPDATED_AT = '2026-12-16T00:12:00+09:00'

with open(PATH, encoding='utf-8') as f:
    d = json.load(f)
shutil.copy(PATH, os.path.join(BASE, 'deals.before.json'))

deals = d['deals']
old_by_id = {x['id']: x for x in deals}

# ---------- 1) 교체 2건 (자정 쿠폰 종료로 가격 인상) ----------
removed = ['new-20261201-01', 'new-20261215-3']
new_deals = [
    {
        "id": "new-20261216-1",
        "name": "라이트 캡형 물티슈 100매 10팩",
        "brand": "베베앙",
        "price": 12360,
        "was": 28720,
        "disc": 56,
        "unitLabel": "1매당",
        "unitValue": 12,
        "unitBase": 1000,
        "unitWord": "매",
        "badges": ["무료배송"],
        "condition": "56% 할인 · 무료배송 · 100매 10팩(1,000매) · 1매당 12원 · 리뷰 24,152(4.8) · 12시 전 결제 시 오늘출발",
        "source": "오늘의집",
        "sourceNote": "12,360원(정가 28,720원·56%, 페이지 표기 56%) · 1매당 12원 · 무료배송(일반택배, 제주/도서 3,000원) · 12시 전 결제 시 오늘출발 · 12/18(금) 이내 도착 90% · 리뷰 24,152(4.8) · 물티슈 랭킹 11위 · 2026-12-16 00:10 오늘의집 상품 페이지 직접 확인(store.ohou.se/goods/868752)",
        "checked": CHECKED,
        "url": "https://store.ohou.se/goods/868752",
        "refUrl": "",
        "note": "교체사유: G마켓 베베앙 77g 로얄 플러스 물티슈 70매 20팩이 자정 쿠폰 종료로 17,930원 → 19,550원(+1,620원·9%) 인상돼, 같은 물티슈 카테고리의 1매당 12원 고할인 특가(오늘의집 단독가)로 교체.",
        "ages": ["infant", "toddler"],
        "cat": "기저귀·물티슈",
        "emoji": "🧻",
        "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-510529932849152.jpg?w=1200",
        "addedAt": "2026-12-16T00:12:00+09:00"
    },
    {
        "id": "new-20261216-2",
        "name": "에어드라이 풀커버 팬티형 기저귀 대형 26매 4팩",
        "brand": "cooing",
        "price": 34900,
        "was": 50900,
        "disc": 31,
        "unitLabel": "1매당",
        "unitValue": 335,
        "unitBase": 104,
        "unitWord": "매",
        "badges": ["무료배송"],
        "condition": "31% 할인 · 무료배송 · 대형(L) 26매×4팩(104매) · 1매당 335원 · 리뷰 29(4.8)",
        "source": "오늘의집",
        "sourceNote": "34,900원(정가 50,900원·31%) · 1매당 335원 · 무료배송(일반택배, 제주 3,000원·도서산간 불가) · 12/18(금) 이내 도착 예정 · 리뷰 29(4.8) · 2026-12-16 00:11 오늘의집 상품 페이지 직접 확인(store.ohou.se/goods/1478671)",
        "checked": CHECKED,
        "url": "https://store.ohou.se/goods/1478671",
        "refUrl": "",
        "note": "교체사유: G마켓 팸퍼스 2025 베이비드라이 팬티 5단계 36매×4팩이 자정 쿠폰 종료로 60,500원 → 66,700원(+6,200원·10%, 1매당 463원) 인상돼, 1매당 335원 쿠잉 팬티형으로 교체.",
        "ages": ["infant", "toddler"],
        "cat": "기저귀·물티슈",
        "emoji": "🍼",
        "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/165839287739966072.jpg?w=1200",
        "addedAt": "2026-12-16T00:12:00+09:00"
    },
]

deals = [x for x in deals if x['id'] not in removed]
deals.extend(new_deals)

# ---------- 2) 확인한 32건 checked 갱신 ----------
targets = [x for x in deals if x.get('checked') == '2026-12-15 22:08']
for x in targets:
    x['checked'] = CHECKED
    suffix = ' · 12/16 00:12 재확인(표시가·할인율 유지·판매중)'
    if suffix.strip() not in x.get('sourceNote', ''):
        x['sourceNote'] = (x.get('sourceNote') or '').rstrip() + suffix

# ---------- 3) 라이브 보충 ----------
IMG = {
 'lv1': 'https://g-selected.pstatic.net/MjAyNjExMTFfMjYz/MDAxNzk0MzU3OTQwOTgz.rmaeqozLI49fgXeo8maTAgOsSSV-1XRVluEhSNTeD7Mg.JtIIRn10xbCm-aD8F2hIVShr3fr49nbfyGSxvZ8VUegg.PNG/image.png?type=f320_480_q90',
 'lv2': 'https://g-selected.pstatic.net/MjAyNjEyMTVfMjk5/MDAxNzk3Mjk4NjAxMTE4.9wlFFLryXsNhKZdNirZG_d8lU2PoZXvAJeePfGql9tsg.y0rBGUxDwpItTRjkm89ZxCDJAS18gYTWGrVVtYy3z8cg.PNG/image.png?type=f320_480_q90',
 'lv3': 'https://g-selected.pstatic.net/MjAyNjExMTdfMTIg/MDAxNzk0OTAwNDUzNTM3.ePoOc02cNDihc5qlr_srY2e-Wb56NCCflxcnvLXoTMUg.-cA4-esQc1DH76fKdMbOxzXYVeJWb247FJ6EiysAflcg.JPEG/image.jpg?type=f320_480_q90',
 'lv4': 'https://g-selected.pstatic.net/MjAyNjExMTJfMjMw/MDAxNzk0NDUwMTEzOTgw.X4y6pkIWjhpc_JuKUMWzQS-cHvqwpHHx99F-tchrwssg.6ahZwWYedL_7_d6gyB3tnpcAgm8HUy-s6N_SpzDjr34g.PNG/image.png?type=f320_480_q90',
 'lv5': 'https://g-selected.pstatic.net/MjAyNjAzMTlfMjQ3/MDAxNzczOTE1MTAwODE5.XfqMkYs_CLlVEHAOXlof-nyz-B6jTuVxBc-kMCjCGTUg.qvr_27GqjNsGP7zT2ahZxSDoGe7-TUUAIRO6knU9-csg.PNG/image.png?type=f320_480_q90',
 'lv6': 'https://g-selected.pstatic.net/MjAyNjAzMTJfMjE2/MDAxNzczMzA3OTI3ODUz.Kpnw_cAUEHsFnNlU852UNWn3sAaQkWt2G8tSAOAhHTcg.QxvSC5VNn2CXXKFoHRXNa13IVz2mMdRyRauBpjDeqq4g.PNG/image.png?type=f320_480_q90',
 'lv7': 'https://g-selected.pstatic.net/MjAyNjEyMTRfMjEw/MDAxNzk3MjMyMTAwODEw.ImXfCTjpAI7NRxuL5tPz7h76crJj0KeAN24n9qzECNgg.qWM0IicfPnpUApyTNL2eiewJxy-tXE1Xu-pywccW7dwg.JPEG/image.jpg?type=f320_480_q90',
 'lv8': 'https://g-selected.pstatic.net/MjAyNjEyMTFfMTEx/MDAxNzk2OTU3MTE4ODM5.pg7vRjJyAmK8_Q-iZkUvYvVj6EYOHV2BsahFF_q7dQ4g.kbAii0CTELgocwGRn8qf0_ZCQRCnlE7metdqy9x0NGwg.PNG/live_up1.png?type=f320_480_q90',
 'lv9': 'https://g-selected.pstatic.net/MjAyNjEyMDdfMjcw/MDAxNzk2NjI1MDM3Njkx.07LZ-k62mGc2-Y-3iLru-chA7_TE1gszoiVvi07Is6wg.8ZiUe8CnFhQc-ctTFptFsGWpRgL5KfTDTe5L2pXBm-sg.PNG/image.png?type=f320_480_q90',
 'lv10': 'https://g-selected.pstatic.net/MjAyNjEwMjJfMTM5/MDAxNzkyNjM1NDg2Njg3.NMfAwqvvq8-iS0mUwpRGgts_EhqzWwvq9JN-GeodmMIg.RQCUtMCl04OgydIwFYJVFmufBA9mJxixfVnangvvgMQg.JPEG/image.jpg?type=f320_480_q90',
 'lv11': 'https://g-selected.pstatic.net/MjAyNjEyMTVfMjg0/MDAxNzk3MzE5MDY2NDYz.3FHSgB2Zf9_nOF3Ve1nG4Cq2moamT3m-ryR-hVltV5wg.aqhZ_P2mW7Nh58-RHHsP5UuA41GwhJaEp8-YTothFRYg.PNG/image.png?type=f320_480_q90',
}

new_lives = [
 {"id":"lv-20261222-1","date":"2026-12-22","time":"10:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍]베리네이처 연말 감사 큐브데이 라이브","tag":"블루밍 데이 · 연말 감사",
  "note":"베리네이처 다진생선 토핑 수산물 큐브 붉은대게살 외 8종 9,500원 → 9,090원(4%) · 배송비 4,000원 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2094376","image":IMG['lv1']},
 {"id":"lv-20261222-2","date":"2026-12-22","time":"10:00","platform":"네이버 쇼핑라이브",
  "title":"[밀크베이비] 2026 연말 결산 역대급 특가 LIVE","tag":"연말 결산 역대급 특가 · 최대 46%",
  "note":"[밀크베이비] 모모레이 리코와핑코 밍크기모 아기티셔츠 42,900원 → 22,900원(46%) · 무료배송 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2124740","image":IMG['lv2']},
 {"id":"lv-20261222-3","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍🎅🏻] 파크론X네이버 홀리데이+세일 LIVE🎄","tag":"📌LIVE 댓글 소통 이벤트 · 홀리데이+세일",
  "note":"파크론 층간소음매트 셀프시공 아기 거실 유아 PVC 롤매트 샌드스톤 17T 50x50 18,950원 → 10,950원(42%) · 무료배송 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2084402","image":IMG['lv3']},
 {"id":"lv-20261222-4","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍]따사룸💙아랫집 걱정 그만! 유아 어린이 실내 층간소음매트","tag":"🎁10M 실리콘 테이프(무광) 증정",
  "note":"따사룸 층간소음 유아 롤매트 마블아이보리 110x50x1.2cm 19,800원 → 11,900원(39%) · 무료배송 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2087987","image":IMG['lv4']},
 {"id":"lv-20261222-5","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍데이즈] 아띠래빗 아기병풍 + 연말결산 국민템🎁","tag":"📢첫구매 고객 알림받기 최대 5%",
  "note":"[베이비바우처] 아띠래빗 아기병풍 터미타임 유아 포스터 한글 병풍책 46,900원 → 33,600원(28%) · 무료배송 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2094220","image":IMG['lv5']},
 {"id":"lv-20261222-6","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍데이즈] 층간소음 잡는 유아 롤매트💙티지오 12월 타임특가💙","tag":"💚구매인증 이벤트💚",
  "note":"티지오매트 우다다 놀이방매트 크림 100x50cm 14T 35,800원 → 17,900원(50%) · 무료배송 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2100892","image":IMG['lv6']},
 {"id":"lv-20261222-7","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[베베쿡] 12월 유아간식 크리스마스 라이브 특가","tag":"유아간식 크리스마스 특가 · 52%",
  "note":"[베베쿡] 쌀쿵 4종 10봉x2개입 52,000원 → 24,700원(52%) · 배송비 2,500원 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2107685","image":IMG['lv7']},
 {"id":"lv-20261222-8","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[맘편한육아X토도원] 연말 감사제🌟올인원 학습패드&특별 구성품🎁","tag":"💰최대 3% 네이버 포인트 적립",
  "note":"[연말 토도페스타] 토도원 2년 + 1년 (전용 패드 포함) & 프린터기 · 판매예정 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2110269","image":IMG['lv8']},
 {"id":"lv-20261222-9","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍] 12월 COMING SOON","tag":"블루밍 12월 COMING SOON",
  "note":"[3팩+3팩] 킨도 프리미엄 베베가드 나이트 팬티형 기저귀 4단계 32매x6팩 170,000원 · 배송비 6,000원 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2123555","image":IMG['lv9']},
 {"id":"lv-20261222-10","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[책육아맘원픽책]야물야물생활동화 초핫딜/[루틴표+색칠놀이]워크시트증정","tag":"★방송중 구매자 전원 증정",
  "note":"야물야물 생활동화&PLUS (한국정서 생활동화·세이펜호환) 110,000원 → 99,000원(10%) · 무료배송 · 루틴표+색칠놀이 워크시트 증정 (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2126568","image":IMG['lv10']},
 {"id":"lv-20261222-11","date":"2026-12-22","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍] 🎄메리 젤리 크리스마스🎄 아기식판/이지컵 ~48%","tag":"선착순 1+1 이벤트",
  "note":"젤리맘 실리콘 스푼포크 케이스 스텐 유아수저 세트 17,900원 → 14,900원(16%) · 배송비 3,000원 · 아기식판/이지컵 최대 48% (12/16 00:12 네이버 캘린더 12/22 키즈 탭 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2132709","image":IMG['lv11']},
 {"id":"lv-20261221-1130","date":"2026-12-21","time":"11:30","platform":"카카오 쇼핑라이브",
  "title":"에스더버니리틀 두근두근 홀리데이룩 특가","tag":"라이브한정 쿠폰+사은품+무배",
  "note":"[에스더버니리틀] 홀리데이룩 특가딜 - 기모 상하복/원피스/티셔츠/레깅스 · 혜택가 공개 예정 · 구매인증 10명 비마인하트프릴원피스 증정·소통왕 5명 투썸플레이스 5천원권 (12/16 00:13 카카오 캘린더 12/21 키즈 탭 신규 오픈 확인)",
  "url":"https://shoppinglive.kakao.com/live/62715",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261214163500_4a2696ef9d28478891b11d539c836c13.jpg?type=thumb&opt=R1080x1080"},
]

lives = d['lives']
existing_urls = {x['url'] for x in lives}
existing_ids = {x['id'] for x in lives}
added = []
for L in new_lives:
    if L['url'] in existing_urls or L['id'] in existing_ids:
        continue
    lives.append(L)
    added.append(L['id'])

# 날짜·시간 순 정렬(같은 시각은 기존 순서 유지)
def key(x):
    return (x['date'], x['time'])
lives_sorted = sorted(lives, key=key)

d['deals'] = deals
d['lives'] = lives_sorted
d['updatedAt'] = UPDATED_AT
d['note'] = d.get('note', '')

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

# ---------- 검증 ----------
ids = [x['id'] for x in deals]
print('deals', len(deals), '| unique ids', len(set(ids)))
import collections
print('sources', collections.Counter(x['source'] for x in deals))
print('checked', collections.Counter(x['checked'] for x in deals))
print('lives', len(lives_sorted), '| added', len(added), added)
print('future updatedAt ok' if UPDATED_AT <= '2026-12-16T00:20:00+09:00' else 'FUTURE!')
print('lives by date', collections.Counter(x['date'] for x in lives_sorted))
print('lives ids unique', len({x['id'] for x in lives_sorted}) == len(lives_sorted))
print('lives urls unique', len({x['url'] for x in lives_sorted}) == len(lives_sorted))
