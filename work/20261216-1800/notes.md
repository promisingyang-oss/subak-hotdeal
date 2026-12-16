# 2026-12-16 18:07 순환 갱신

- 쿠팡: 가장 오래된 항목 `new-20261207-02` 홈앤키즈 제주유정란 계란쿠키(vp/products/7260955878) web_fetch → **403(crawl_http_403)** → 규칙대로 추가 시도 없이 중단, 쿠팡 38건 checked 유지(12-14 21:17 구간 약 45시간 미확인).
- 비쿠팡 34건 (checked 2026-12-16 16:06: 오늘의집 23 · G마켓 7 · 무신사 4) 전부 실제 페이지 확인 → **가격 변동 0 · 품절 0 · 유지 34**. checked 2026-12-16 18:07.
  - 오늘의집 23건: curl_cffi(chrome124)로 상품 페이지 HTML 수신(23/23 200) 후 JSON-LD `Product.offers`(price·StrikethroughPrice·availability·reviewCount)와 본문 배송 문구 대조. OLOLA 1건은 JSON-LD가 없어 본문 상태값(sellingPrice 47900·regularPrice 76000·isSoldOut false·isBuyable true·무료배송·지금 주문시 내일 출발)으로 확인.
  - 무신사 4건 · G마켓 7건: curl_cffi 403 → `web_fetch`로 본문 확인(11/11 열림).
  - 저장: pages/*.html, parsed_ohou.json, fetch_status.json, deals.before.json.
  - 조건 표기 갱신 3건(가격 변동 아님):
    - `ohou-new-04` 베베앙 프리미엄 73평량 클래스: 리뷰 20,357 → 20,359.
    - `new-20261201-14` 네이쳐러브메레 흡착식판: 12/19(토)까지 86% → 90%.
    - `new-20261129-12` 산지직송 세척사과 5kg: 12/21(월)까지 97% → 12/19(토)까지 80%.
  - 그 외 배송 문구·도착 확률·가격·정가·할인율은 카드값과 일치.
- 라이브 147 유지.
  - 시작 제거 0: 18:07 기준 lives의 12/16 방송은 19:00 네이버 2건 · 20:00/20:30 카카오 3건 모두 시작 전. 카카오 ON_AIR 63010은 17:08에 이미 제거됨.
  - 새 날짜 미오픈 확인(추가 없음): 네이버 캘린더 날짜 탭 12/13~12/22 (12/23 없음) · 카카오 날짜 탭 12/15~12/21 (12/22 없음) 브라우저 직접 확인. API상 12/23~24 예정은 있으나 화면 탭 미오픈이라 넣지 않음.
  - 17:00 대비 네이버 신규 3건(헬스헬퍼 12/17 10:30·19:30, 하루틴 비타민D 12/21 10:30)은 모두 성인 건기식 → 제외. 카카오 신규분은 12/22~24 미오픈 날짜뿐.
  - 캘린더에서 빠진 종가(2102151)·젤리맘(2132709)은 livebridge 페이지 유효(expectedStartDate 일치·confirmStatus PENDING) → 유지.
- build.py 후 embedded == deals.json(True), 미래 시각 0, 딜·라이브 id/url 중복 0, weekend/gonggu 보존.
- SOURCES.md에 18:00 회차 절 append, 커밋 메시지 "Update hot deals (2026-12-16 18:07)".
