#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-17 09:00 순환 갱신
# - 비쿠팡 30건(checked 07:14) 확인 → 유지 29 · 가격 인상 1(G마켓 캐릭토피아 잠옷) → 교체 1
# - 쿠팡: 1건(2026-12-14 21:17 1순위) web_fetch → 403 → 즉시 중단(36건 checked 유지)
# - 라이브: 09:05 기준 이미 시작한 12/17 08:30 카카오 2건 제거
import json, shutil, os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, '..', '..', 'deals.json')

STAMP = '2026-12-17 09:14'      # 실제 confirm 시각 (web_fetch 09:07~09:14)
SHORT = '12/17 09:14'
UPDATED_AT = '2026-12-17T09:21:00+09:00'
ISO = '2026-12-17T09:14:00+09:00'

with open(PATH, encoding='utf-8') as f:
    d = json.load(f)
shutil.copy(PATH, os.path.join(BASE, 'deals.backup.0900_1217.json'))

# ---------- 0) 대상 검증: 07:14 비쿠팡 30건 ----------
targets = [x for x in d['deals'] if x.get('checked') == '2026-12-17 07:14']
assert len(targets) == 30, len(targets)
assert all(x['source'] != '쿠팡' for x in targets)
assert any(x['id'] == 'new-20261214-6' for x in targets)

# ---------- 1) 비쿠팡 30건: 페이지 확인 결과 ----------
# url -> (cond_new or None, note)
upd = {
 'https://store.ohou.se/goods/3217301': (None, '오늘의집 20,160원·정가 25,000원(19%) 유지·무료배송·15:00까지 결제 시 오늘 출발·내일(금) 이내 도착'),
 'https://store.ohou.se/goods/3035712': (None, '오늘의집 18,500원·정가 25,900원(28%) 유지·무료배송·12/21(월) 이내 90%'),
 'https://store.ohou.se/goods/4008768': (None, '오늘의집 25,900원·정가 45,900원(43%) 유지·무료배송·12:00까지 결제 시 오늘 출발·12/21(월) 이내 94%'),
 'https://store.ohou.se/goods/4137145': (None, '오늘의집 59,800원·정가 82,000원(27%) 유지·무료배송·12:00까지 결제 시 오늘 출발·12/21(월) 이내 93%'),
 'https://store.ohou.se/goods/4226936': (None, '오늘의집 53,900원·정가 69,000원(21%) 유지·무료배송·14:00까지 결제 시 오늘 출발·12/21(월) 이내 91%'),
 'https://store.ohou.se/goods/4041706': (None, '오늘의집 67,500원·정가 89,700원(24%) 유지·무료배송·17:00까지 결제 시 오늘 출발·12/21(월) 이내 90%'),
 'https://store.ohou.se/goods/1827083': (None, '오늘의집 13,500원·정가 29,900원(54%) 유지·무료배송·12/21(월) 이내 93%'),
 'https://store.ohou.se/goods/4264902': (None, '오늘의집 28,900원·정가 42,900원(32%) 유지·무료배송·14:00까지 결제 시 오늘 출발·내일(금) 이내 도착'),
 'https://store.ohou.se/goods/923518': (None, '오늘의집 52,900원·정가 120,000원(55%) 유지·무료배송·12:00까지 결제 시 오늘 출발·내일(금) 이내 도착'),
 'https://store.ohou.se/goods/4054654': (None, '오늘의집 11,900원·정가 19,900원(40%) 유지·무료배송·12/21(월) 이내 84%·리뷰 1,707'),
 'https://store.ohou.se/goods/3035734': (None, '오늘의집 24,900원·정가 49,000원(49%) 유지·무료배송·14:00까지 결제 시 오늘 출발·12/21(월) 이내 95%'),
 'https://store.ohou.se/goods/3618992': ('무료배송(제주/도서 5,000원) · 필터 21개 포함 · 특가 · 12:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 93%',
    '오늘의집 82,000원·정가 109,000원(24%) 유지·무료배송·특가·12:00까지 결제 시 오늘 출발·12/21(월) 이내 93%'),
 'https://store.ohou.se/goods/3559531': (None, '오늘의집 13,230원·정가 23,900원(44%) 유지·무료배송·12:00까지 결제 시 오늘 출발·12/21(월) 이내 93%'),
 'https://store.ohou.se/goods/4153054': (None, '오늘의집 17,000원·정가 28,000원(39%) 유지·배송 3,000원(7만원 이상 무료)·14:00까지 결제 시 오늘 출발·12/21(월) 이내 89%'),
 'https://store.ohou.se/goods/2667430': ('무료배송(도서산간 3,000원·제주 배송불가) · 450g 2개 · 12/22(화) 이내 도착 99%',
    '오늘의집 11,800원·정가 12,800원(7%) 유지·무료배송·12:00까지 결제 시 오늘 출발·12/22(화) 이내 99%'),
 'https://store.ohou.se/goods/3449050': (None, '오늘의집 17,900원·정가 22,200원(19%) 유지·무료배송·12:00까지 결제 시 오늘 출발·내일(금) 이내 도착'),
 'https://store.ohou.se/goods/3725391': (None, '오늘의집 19,900원·정가 43,800원(54%) 유지·무료배송·12/22(화) 이내 99%'),
 'https://store.ohou.se/goods/3808163': (None, '오늘의집 17,900원·정가 25,700원(30%) 유지·무료배송·내일(금) 이내 도착'),
 'https://store.ohou.se/goods/2070133': (None, '오늘의집 11,900원·정가 22,900원(48%) 유지·무료배송·13:00까지 결제 시 오늘 출발·12/21(월) 이내 91%'),
 'https://store.ohou.se/goods/4228283': (None, '오늘의집 27,240원·정가 42,600원(36%) 유지·특가·무료배송·12:00까지 결제 시 오늘 출발·12/22(화) 이내 98%'),
 'https://www.musinsa.com/products/5661722': (None, '무신사 21,330원·정가 40,000원(47%) 유지·후기 68(4.9)·오늘 22시까지 결제 시 내일(금) 도착보장'),
 'https://www.musinsa.com/products/5721821': (None, '무신사 63,000원·정가 115,000원(45%) 유지·결산 빅세일·후기 7(4.9)·판매중'),
 'https://www.musinsa.com/products/5484581': (None, '무신사 12,900원·정가 21,000원(39%) 유지·후기 20(5.0)·판매중'),
 'https://www.musinsa.com/products/5485430': (None, '무신사 12,900원·정가 21,000원(39%) 유지·후기 47(4.8)·판매중'),
 'https://www.musinsa.com/products/5750801': (None, '무신사 120,340원·정가 239,000원(50%) 유지·최저가 도전·판매중'),
 'https://www.29cm.co.kr/products/4369348': (None, '29CM 42,900원·정가 50,900원(16%) 유지·리뷰 16·배송 3,000원(7만원 이상 무료)'),
 'https://www.29cm.co.kr/products/4132936': ('배송 3,000원(7만원 이상 무료) · 리뷰 230 · 예약배송 12/23 이내 배송 시작',
    '29CM 19,800원·정가 23,900원(17%) 유지·리뷰 230·배송 3,000원(7만원 이상 무료)'),
 'https://www.29cm.co.kr/products/4369343': (None, '29CM 26,900원·정가 32,900원(18%) 유지·KC인증 CB014A653-3006·리뷰 20·배송 3,000원(7만원 이상 무료)'),
 'https://store.kakao.com/fraisbellon/products/88715049': (None, '카카오톡딜 28,500원~·정가 33,000원(13%) 유지·무료배송·리뷰 28·판매중'),
}

updated, missing = 0, []
for x in d['deals']:
    if x.get('checked') != '2026-12-17 07:14' or x['source'] == '쿠팡':
        continue
    if x['id'] == 'new-20261214-6':
        continue  # 교체 대상
    u = x['url']
    if u not in upd:
        missing.append(u)
        continue
    cond, note = upd[u]
    if cond:
        x['condition'] = cond
    x['sourceNote'] = x['sourceNote'] + ' · %s 재확인(%s) → 유지' % (SHORT, note)
    x['checked'] = STAMP
    updated += 1

print('updated', updated, 'missing', len(missing))
for m in missing:
    print('MISSING', m)
assert updated == 29 and not missing, (updated, missing)

# ---------- 2) G마켓 캐릭토피아 잠옷 가격 인상(11,130 → 12,100원) → 교체 ----------
old = next(x for x in d['deals'] if x['id'] == 'new-20261214-6')
old['sourceNote'] = old['sourceNote'] + ' · ' + SHORT + ' 재확인(G마켓 쿠폰가 12,100원·기존가 46,300원·73% → 11,130원에서 970원 인상, 교체)'
old['checked'] = STAMP

d['deals'] = [x for x in d['deals'] if x['id'] != 'new-20261214-6']
assert not any(x['id'] == 'new-20261217-1' for x in d['deals'])

new_deal = {
 "id": "new-20261217-1",
 "name": "알럽키즈 주니어 아동 성인 잠옷 내의 피치웜 신상 실내복",
 "brand": "알럽키즈",
 "price": 6210,
 "was": 14100,
 "disc": 55,
 "unitLabel": "",
 "unitValue": None,
 "unitBase": None,
 "unitWord": "",
 "badges": ["무료배송"],
 "condition": "55% 할인 · 무료배송 · 스타배송 내일(금) 12/18 도착보장(오후 1시 전 주문) · 주니어 아동~성인 잠옷·내복 · 쿠폰가 기준",
 "source": "G마켓",
 "sourceNote": "6,210원 쿠폰가(기존가 14,100원·페이지 표기 할인율 55%) · 무료배송(스타배송, 오후 1시 전 주문 시 내일(금) 12/18 도착보장·강남구 역삼동 기준) · 제주 3,000원/도서산간 5,000원 · 주니어 아동~성인 사이즈 옵션(제목 6940~ 표기) · 알럽키즈1 판매 · 2026-12-17 09:14 G마켓 상품 페이지 직접 확인(goodscode=3582842405, 쿠폰가·판매중)",
 "checked": STAMP,
 "url": "https://item.gmarket.co.kr/Item?goodscode=3582842405",
 "refUrl": "",
 "note": "교체사유: 캐릭토피아 아동 잠옷 파자마 상하세트(new-20261214-6)가 12/17 09시 페이지에서 쿠폰가 11,130원 → 12,100원(기존가 46,300원·73%, +970원·8.7%)으로 올라, 같은 키즈 잠옷·실내복 카테고리의 G마켓 특가(쿠폰가 6,210원·기존가 14,100원·55%, 스타배송 내일 도착보장)로 교체.",
 "ages": ["toddler", "kids"],
 "cat": "키즈",
 "emoji": "🧦",
 "image": "https://gdimg.gmarket.co.kr/3582842405/still/1000",
 "addedAt": ISO,
}
d['deals'].append(new_deal)

# ---------- 3) 라이브: 09:05 기준 이미 시작한 12/17 08:30 카카오 2건 제거 ----------
remove_ids = {'lv-20261217-224', 'lv-20261217-225'}
before_lives = len(d['lives'])
d['lives'] = [x for x in d['lives'] if x['id'] not in remove_ids]
print('lives', before_lives, '->', len(d['lives']))

# ---------- 4) updatedAt ----------
d['updatedAt'] = UPDATED_AT

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

print('deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
