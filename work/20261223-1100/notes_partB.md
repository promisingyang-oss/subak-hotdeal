# 2026-12-23 11:00 교체 파트 B (39건) 작업 메모

- 산출물: `subak-hotdeal/work/20261223-1100/draft_partB.json` (39건, `new-20261223-b1`~`b39`)
- 추출: `subak-hotdeal/deals.json`에서 `addedAt <= 2026-12-20T11:10:00+09:00`이고 `cat`이 간식·음료·유제품·분유·이유식·냉동·간편식·과일·채소인 항목 → 39건 (`old_ids_partB.json`: count 39, byCat)
  - 간식 11 · 음료·유제품 10 · 분유·이유식 7 · 냉동·간편식 7 · 과일·채소 4
- 판매처: 오늘의집 39. checked `2026-12-23 11:24`, addedAt `2026-12-23T11:24:00+09:00`
- deals.json / index.html / git 수정·푸시 없음.

## 확인 방법
- `store.ohou.se/goods/{id}`를 curl_cffi chrome124로 열어 임베디드 Product JSON의 `sellingPrice`·`originalPrice`·`isSoldOut:false`·`isBuyable:true`·`isFreeDelivery`·`reviewAvg`·`reviewCount`·`scrapCount`·`deliveryExpectation`·`rankInfo`·`discountPlans`와 JSON-LD 옵션/구성을 확인.
- og:image 39건 전부 GET 200, 최소변 640px 이상(640~1200px) 재확인. 후보 중 og:image 600×600 이하(예: 3467040·1831783·3467026·3323901·2397046·4041706 등)는 탈락시켰고, 최종 39건은 전부 통과.
- 무료배송 36건(제주/도서산간 추가요금·배송불가 문구는 상품 페이지 DeliveryDisclaimer 값), 조건부 무료배송 3건(b2 배송비 3,000원·50,000원 이상 무료 / b27·b28 배송비 3,000원·30,000원 이상 무료).
- 해외직구(오늘의집 `isOverseasPurchase:true`): b24 홀레 4단계, b25 힙 프레. b25는 구매 TOP 50 분유.

## 중복·검증
- 현재 deals.json 100건과 URL·상품명 중복 0. draft 내 id·url·상품명 중복 0.
- 파트 A 초안(`draft_partA.json`, 36건)과 URL·상품명·id 중복 0.
- 스키마: deals.json 항목 키 23개와 동일. price<was, 할인율 일치(round 검증), isSoldOut false/isBuyable true, 품절 키워드 없음.
- 교체 매핑(같은 카테고리 old id 순서대로 1:1): 간식 b1~b11←구 b1~b11 / 음료 b12~b21←구 b12~b21 / 분유 b22~b28←구 b28~b34 / 냉동 b29~b35←구 b35~b41 / 과일 b36~b39←구 b22,b23,b24,b26. sourceNote에 구 id·이름·가격 기록.
- 파트 A와 달리 draft_partB의 `unit` 단가는 100g당·1팩당·1매당·1개당으로 계산 가능한 항목만 채움(옵션 혼합상품 b7·b30·b34는 null).

## 할인율 상위 5
1. 늘신선 [고창] 김민상 농부 황토밭 꿀밤고구마 3kg / 5kg — 31,900→9,900원(68%, 과일·채소)
2. 이프레시 26년 첫수확 햇배 4.5kg — 29,900→10,400원(65%, 과일·채소)
3. 늘신선 [익산] 특품 특고당도 샤인머스켓 2kg / 4kg — 49,900→17,900원(64%, 과일·채소)
4. 연세우유 고칼슘 두유 200ml 24팩 — 29,900→12,400원(58%, 음료·유제품)
5. (57% 동률 3건) 욜로부로 호랭이방앗간 떡 골라잡기 세트 20,900→8,900원 / 매일유업 매일두유 저당 검은콩+고단백 플레인 48팩 79,200→33,900원 / 마녀바스켓 맘스터치 통살 치킨텐더 1kg 33,900→14,500원

## 참고 (하위 할인율)
- b26 남양유업 임페리얼 드림 XO 골드 2단계 800g 6캔 17%(160,000→132,000), b25 힙 프레 24%, b11 알밤 두부과자 26%
- 리뷰 0: b7 상투과자, b10 우리아이 처음먹는 과자, b12 연세우유 고칼슘 두유, b24 홀레, b27·b28 짱죽
