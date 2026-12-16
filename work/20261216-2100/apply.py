#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-16 21:00 순환 갱신
# - 비쿠팡 28건(checked 19:04) 확인 → 유지 28 · checked 갱신
# - 쿠팡: 48시간 만에 페이지 열림 → 11건 확인(유지 9 · 가격 인상 1·상품 변경 1 → 교체 2), 이후 504 → 즉시 중단(27건 미확인 유지)
# - 라이브: 시작한 12/16 20:30 2건 제거
import json, shutil, os
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
now = datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
SHORT = now.strftime('%m/%d %H:%M')
ISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, '..', '..', 'deals.json')

with open(PATH, encoding='utf-8') as f:
    d = json.load(f)
shutil.copy(PATH, os.path.join(BASE, 'deals.before.json'))

# ---------- 0) 백업 검증: 19:04 비쿠팡 28건 ----------
targets = [x for x in d['deals'] if x.get('checked') == '2026-12-16 19:04']
assert len(targets) == 28, len(targets)
assert all(x['source'] != '쿠팡' for x in targets)

# ---------- 1) 비쿠팡 28건: 페이지 확인 결과 (모두 가격·재고 유지) ----------
notes_non_coupang = {
 'https://store.ohou.se/goods/3217301': '오늘의집 20,160원·정가 25,000원(19%) 유지·무료배송·12/18(금) 이내',
 'https://store.ohou.se/goods/3035712': '오늘의집 18,500원·정가 25,900원(28%) 유지·무료배송·12/18(금) 90%',
 'https://store.ohou.se/goods/4008768': '오늘의집 25,900원·정가 45,900원(43%) 유지·무료배송·12/18(금) 94%',
 'https://store.ohou.se/goods/4137145': '오늘의집 59,800원·정가 82,000원(27%) 유지·무료배송·12/18(금) 93%',
 'https://store.ohou.se/goods/4226936': '오늘의집 53,900원·정가 69,000원(21%) 유지·무료배송·12/18(금) 91%',
 'https://store.ohou.se/goods/4041706': '오늘의집 67,500원·정가 89,700원(24%) 유지·무료배송·12/18(금) 90%',
 'https://store.ohou.se/goods/1827083': '오늘의집 13,500원·정가 29,900원(54%) 유지·무료배송·12/18(금) 93%',
 'https://store.ohou.se/goods/4264902': '오늘의집 28,900원·정가 42,900원(32%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/923518': '오늘의집 52,900원·정가 120,000원(55%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/4054654': '오늘의집 11,900원·정가 19,900원(40%) 유지·무료배송·12/18(금) 84%',
 'https://store.ohou.se/goods/3035734': '오늘의집 24,900원·정가 49,000원(49%) 유지·무료배송·12/18(금) 95%',
 'https://store.ohou.se/goods/3618992': '오늘의집 82,000원·정가 109,000원(24%) 유지·무료배송·12/18(금) 93%',
 'https://store.ohou.se/goods/3559531': '오늘의집 13,230원·정가 23,900원(44%) 유지·무료배송·12/18(금) 93%',
 'https://store.ohou.se/goods/4153054': '오늘의집 17,000원·정가 28,000원(39%) 유지·배송 3,000원(70,000원↑ 무료)·12/18(금) 88%',
 'https://store.ohou.se/goods/2667430': '오늘의집 11,800원·정가 12,800원(7%) 유지·무료배송·12/21(월) 99%',
 'https://store.ohou.se/goods/3449050': '오늘의집 17,900원·정가 22,200원(19%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/3725391': '오늘의집 19,900원·정가 43,800원(54%) 유지·무료배송·12/21(월) 99%',
 'https://store.ohou.se/goods/3808163': '오늘의집 17,900원·정가 25,700원(30%) 유지·무료배송·12/18(금)',
 'https://www.musinsa.com/products/5661722': '무신사 21,330원·정가 40,000원(47%) 유지·후기 4.9(68)·오늘 22시까지 결제 시 내일(목) 도착보장',
 'https://www.musinsa.com/products/5721821': '무신사 63,000원·정가 115,000원(45%) 유지·후기 4.9(7)·키즈 세트 의류 1위',
 'https://www.musinsa.com/products/5484581': '무신사 12,900원·정가 21,000원(39%) 유지·후기 5.0(20)',
 'https://www.musinsa.com/products/5485430': '무신사 12,900원·정가 21,000원(39%) 유지·후기 4.8(47)',
 'https://www.musinsa.com/products/5750801': '무신사 120,340원·정가 239,000원(50%) 유지·최저가 도전',
 'https://www.29cm.co.kr/products/4369348': '29CM 42,900원·정가 50,900원(16%) 유지·예약 배송 12/23 이내·리뷰 16',
 'https://www.29cm.co.kr/products/4132936': '29CM 19,800원·정가 23,900원(17%) 유지·예약 배송 12/23 이내·리뷰 229',
 'https://www.29cm.co.kr/products/4369343': '29CM 26,900원·정가 32,900원(18%) 유지·예약 배송 12/18 이내·리뷰 20',
 'https://item.gmarket.co.kr/Item?goodscode=221707680': 'G마켓 쿠폰가 11,130원·기존가 46,300원(75%) 유지·무료배송(한진)·오늘출발 마감(내일 출발)·12/18(금) 89%',
 'https://store.kakao.com/fraisbellon/products/88715049': '카카오톡딜 28,500원~·정가 33,000원(13%) 유지·무료배송·리뷰 28',
}
n = 0
for x in targets:
    key = x['url']
    assert key in notes_non_coupang, key
    x['sourceNote'] = (x.get('sourceNote') or '').rstrip() + ' · ' + SHORT + ' 재확인(' + notes_non_coupang[key] + ') → 유지'
    x['checked'] = STAMP
    n += 1
print('non-coupang updated:', n)

# ---------- 2) 쿠팡: 페이지가 열려 확인한 11건 ----------
# 유지 9건 — checked 갱신 + sourceNote + condition 갱신(배송 문구가 12/15 기준으로 낡아 있었음)
coupang_kept = {
 'ggomaggokka-02': ('쿠팡 36,900원·정가 129,000원(71%) 유지·무료배송·내일(목) 12/17 도착·상품평 36',
                    '무료배송 · 방수·방풍 · 내일(목) 12/17 도착 · 상품평 36'),
 'ggomaggokka-05': ('쿠팡 28,880원·정가 79,880원(63%) 유지·무료배송·내일(목) 12/17 도착·상품평 41',
                    '무료배송 · 79,880원 → 28,880원(10,000원 쿠폰) · KC인증 · 내일(목) 12/17 도착 · 상품평 41'),
 'ggomayongpum-02': ('쿠팡 29,990원·정가 41,900원(28%) 유지·무료배송·내일(목) 12/17 도착·상품평 9,879',
                     '무료배송 · 대형(L) 128매(1매당 234원) · 내일(목) 12/17 도착 · 상품평 9,879'),
 'new-20261129-27': ('쿠팡 15,610원·정가 20,000원(21%) 유지·무료배송·모레(금) 12/18 도착 예정·상품평 10,150',
                     '200ml 24입 · 100ml당 325원 · 상품평 10,150 · 모레(금) 12/18 도착 예정'),
 'new-20261130-13': ('쿠팡 16,900원·정가 26,500원(36%) 유지·무료배송·모레(금) 12/18 도착 예정·상품평 186',
                     '무료배송 · 200ml 6종 12개 · 모레(금) 12/18 도착 예정 · 상품평 186'),
 'new-20261130-15': ('쿠팡 와우할인가 15,730원(39%·정가 26,000원)·일반 15,890원(38%) 유지·무료배송·내일(목) 12/17 도착·상품평 2,025',
                     '120g 2세트(8봉·240g) · 무료배송 · 내일(목) 12/17 도착 · 상품평 2,025'),
 'new-20261201-03': ('쿠팡 34,500원·정가 98,000원(64%) 유지·무료배송·내일(목) 12/17 도착·상품평 326',
                     '무료배송 · 아동 웰론 롱패딩 · 내일(목) 12/17 도착 · 상품평 326'),
 'new-20261201-04': ('쿠팡 와우할인가 19,350원(58%·정가 46,600원)·일반 21,500원(53%) 유지·품절임박 8개 표기·무료배송·내일(목) 12/17 도착·상품평 670',
                     '무료배송 · 흡착식판 3구 2개(아이보리 등 4색) · 1개당 9,675원 · 품절임박(8개) · 상품평 670 · 내일(목) 12/17 도착'),
 'new-20261207-02': ('쿠팡 5,730원·정가 7,800원(26%) 유지·10g당 573원·상품평 1,535·한 달 900명 이상 구매·내일(목) 12/17 도착',
                     '5,730원(26%, 정가 7,800원) · 50g×2(100g) · 10g당 573원 · 내일(목) 12/17 도착'),
}
by_id = {x['id']: x for x in d['deals']}
for did, (note, cond) in coupang_kept.items():
    x = by_id[did]
    assert x['source'] == '쿠팡'
    x['sourceNote'] = (x.get('sourceNote') or '').rstrip() + ' · ' + SHORT + ' 재확인(쿠팡 상품 페이지 200 열림 · ' + note + ' → 유지)'
    x['checked'] = STAMP
    x['condition'] = cond
print('coupang kept:', len(coupang_kept))

# 교체 2건 제거
removed_ids = ['ggomayongpum-04', 'new-20261129-08']
d['deals'] = [x for x in d['deals'] if x['id'] not in removed_ids]

# 신규 2건
new_deals = [
 {
  "id": "new-20261216-3",
  "name": "시치미 쓱 데일리 엠보싱 물티슈 대용량 캡형 100매 10팩 EWG 올그린 저자극 레이온",
  "brand": "한스웰",
  "price": 11900,
  "was": 22900,
  "disc": 48,
  "unitLabel": "1매당",
  "unitValue": 12,
  "unitBase": 1000,
  "unitWord": "매",
  "badges": ["무료배송"],
  "condition": "48% 할인 · 무료배송 · 캡형 100매 10팩(1,000매) · 1매당 12원 · 리뷰 146(4.9) · 지금 주문 시 내일 출발 · 12/18(금) 이내 91%",
  "source": "오늘의집",
  "sourceNote": "11,900원(정가 22,900원·48%) · 1매당 12원(10매당 119원) · 무료배송(일반택배, 제주/도서산간 5,000원) · 지금 주문 시 내일 출발 · 12/18(금) 이내 도착 예정 91% · 리뷰 146(4.9) · 물티슈 랭킹 42위 · 50gsm 프리미엄 엠보싱·EWG 그린 · 2026-12-16 21:10 오늘의집 상품 페이지 직접 확인(store.ohou.se/goods/2070133, ON_SALE·isSoldOut false)",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/2070133",
  "refUrl": "",
  "note": "교체사유: 쿠팡 베베앙 오리지널 플러스 물티슈 100매 10팩(ggomayongpum-04)이 48시간 만에 페이지가 열렸으나 12,700원 → 13,480원(와우할인가·45%, 일반 13,900원·44%)으로 780원(+6.1%) 인상돼, 같은 기저귀·물티슈 카테고리의 1매당 12원 특가(오늘의집 48%·리뷰 146)로 교체. 기존보다 1,580원 저렴.",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧻",
  "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/168385550324808032.jpg?w=1200",
  "addedAt": ISO
 },
 {
  "id": "new-20261216-4",
  "name": "남양유업 첫 100일 분유 산양/ 아이엠마더/ 임페리얼OX 택1 360g 3개입",
  "brand": "남양유업",
  "price": 27240,
  "was": 42600,
  "disc": 36,
  "unitLabel": "1캔당",
  "unitValue": 9080,
  "unitBase": 3,
  "unitWord": "캔",
  "badges": ["무료배송"],
  "condition": "36% 할인 · 무료배송 · 360g×3개입(1캔당 9,080원) · 리뷰 20(5.0) · 임페리얼XO 기준(아이엠마더·산양 옵션은 가격 상이) · 지금 주문 시 내일 출발 · 12/21(월) 이내 98%",
  "source": "오늘의집",
  "sourceNote": "27,240원(정가 42,600원·36%) · 360g×3개입(1캔당 9,080원) · 무료배송(일반택배, 제주/도서산간 3,000원) · 지금 주문 시 내일 출발 · 12/21(월) 이내 도착 예정 98% · 리뷰 20(5.0) · 분유 랭킹 10위 · 옵션: 첫 100일 임페리얼XO 27,240원 / 아이엠마더·유기농 산양 첫 100일은 옵션별 가격 상이(카드 가격은 임페리얼XO 기준) · 2026-12-16 21:10 오늘의집 상품 페이지 직접 확인(store.ohou.se/goods/4228283, ON_SALE·isSoldOut false)",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/4228283",
  "refUrl": "",
  "note": "교체사유: 쿠팡 배냇밀 소고기 표고버섯 쌈배추죽 후기 이유식 100g 10개(new-20261129-08) 페이지가 48시간 만에 열렸으나 다른 상품(배냇밀 완료기 소고기 브로콜리 버섯진밥 100g×5개, 13,730원·3%)으로 바뀌어 기존 상품을 확인할 수 없어, 같은 분유·이유식 카테고리의 분유 랭킹 10위 특가로 교체.",
  "ages": ["infant"],
  "cat": "분유·이유식",
  "emoji": "🍼",
  "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/27831695/1789536631021.jpg?w=1200",
  "addedAt": ISO
 },
]
d['deals'].extend(new_deals)

# ---------- 3) 라이브: 시작한 12/16 20:30 방송 2건 제거 ----------
started = {'lv-20261216-1132', 'lv-20261216-215'}
before_lives = len(d['lives'])
d['lives'] = [l for l in d['lives'] if l['id'] not in started]
print('lives', before_lives, '->', len(d['lives']))

# ---------- 4) updatedAt ----------
d['updatedAt'] = ISO

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('STAMP', STAMP, 'ISO', ISO)
print('deals', len(d['deals']), 'lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
