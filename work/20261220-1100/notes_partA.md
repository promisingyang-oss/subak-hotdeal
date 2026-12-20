# 2026-12-20 11:00 교체 파트 A 초안 메모 (41건)

- 산출물: `subak-hotdeal/work/20261220-1100/draft_partA.json` (41건, `new-20261220-a1`~`a41`).
- `deals.json`·`index.html`·git은 수정/푸시하지 않음.
- 구성: 키즈 20(a1~a20) · 유아용품 12(a21~a32) · 기저귀·물티슈 9(a33~a41).
- 판매처: 오늘의집 30 · 29CM 9 · G마켓 2. (쿠팡은 `curl_cffi` chrome124/110으로 대표 1건 403 Access Denied 확인 후 중단)
- 확인 시각: `checked` 2026-12-20 11:12, `addedAt` 2026-12-20T11:10:00+09:00.

## 확인 방법
- 오늘의집: `store.ohou.se/goods/{id}`를 `curl_cffi chrome124`로 열어 JSON-LD `offers.price`·`priceSpecification.price`(정가)·`availability`와 본문 `isSoldOut:false`·`isBuyable:true`, 평점·리뷰, 제주/도서 추가비, 예상 도착일을 확인. 30건 전건 정상 확인.
- 29CM: `www.29cm.co.kr/products/{id}`를 `curl_cffi chrome110`으로 열어 화면 표시가(`totalDiscountedItemPrice`/`totalDiscountedRate`)와 JSON-LD `availability`(전건 InStock)를 확인. 상품 쿠폰(PRODUCT_SINGLE_COUPON) 3건(4236191·4144972·3880805), 장바구니 쿠폰(CART_SINGLE_COUPON) 1건(4309995)은 표시가 기준으로 기록하고 condition/sourceNote에 쿠폰 적용가임을 표기.
- G마켓: `web_fetch`로 `item.gmarket.co.kr/Item?goodscode=…` 본문의 기존가·할인률·쿠폰가·배송/도착 예정을 확인(2101090110·2722549520).
- 대표 이미지: 41건 전부 내려받아 HTTP 200 + 해상도 640px 이상 확인(1000~1200px 정사각 대부분). 오늘의집 3795108은 대표 og:image가 600×600이라 1200×1200 대체 상품이미지(`productions/images/v1-447566655615104.jpg?w=1200`)로 교체.
- 640px 미달로 후보 교체: 4137121·4137156(킨도, 500px) → 4304470(킨도 가디언즈 팬츠)·4331901(킨도 에어쿨쿨 팬티), 1942391(양말, 600px)·3133722(발토시, 600px) → 2132171(아동 핸들 장화)·3645110(프랑브아즈 에코백).

## 중복·검증
- `old_ids.json` 82건·`keep_ids.json` 18건·현재 `deals.json` 100건과 URL/상품명 중복 0. draft 내 id·url·상품명 중복 0.
- 스키마: `deals.json`의 `deals[0]` 키 23개와 순서·키 일치. `price < was`, 할인율 계산 일치.
- 단가: 물티슈 5건은 70매×20팩=1,400매 기준 1매당(18~30원), 기저귀 4건은 1BOX 팩수 기준 1팩당.

## 할인율 상위
1. 밀크마일 겨울 세일페스타 기모 홀리데이룩 특가 모음 — 33,300→7,500원(77%, G마켓)
2. 키즈꼬모 26 겨울 신상 상하복세트 특가 모음 — 43,000→10,200원(76%, G마켓)
3. 도씨 소프킨 프레첼 긴팔 키즈 실내복 세트 — 35,000→8,400원(76%, 29CM)
4. 퍼기 실리콘 지퍼백 소+중+대 3P세트 — 71,500→23,900원(66%, 오늘의집)
5. 컬럼비아 키즈 소프트 미드 패딩점퍼(모스) — 159,000→65,000원(59%, 29CM)
6. 오프아워 [2SET] 버터크림 키즈 긴팔 잠옷 세트 — 77,800→33,900원(56%, 29CM)
