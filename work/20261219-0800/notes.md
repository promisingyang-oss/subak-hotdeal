# 2026-12-19 08:04 회차 작업 기록

- 순환 25건(2026-12-18 23:10 구간: 오늘의집 24 · G마켓 1) 전건 가격 유지·품절 0 → 교체 0.
  - 오늘의집 24건: curl_cffi chrome124 HTTP 200, sellingPrice/regularPrice 일치, isSoldOut false·isBuyable true (`verify_ohou.json`).
  - G마켓 b29: curl_cffi 3개 프로파일 403 → `web_fetch`로 확인. 20,400원 쿠폰가·기존가 27,900원(26%) 유지, 무료배송(CJ), 출발 12/23(수)·도착 12/24(목) 99%로 변경 → condition 문구 정정.
  - 쿠팡 대표 1건(curl_cffi chrome124·chrome110) 403 → 즉시 중단.
  - checked 25건 2026-12-19 08:04로 갱신, updatedAt 2026-12-19T08:04:00+09:00. weekend·gonggu·lives 보존 확인.
- 라이브: 지난 방송 0건 제거, 신규 0건(네이버 신규 42·카카오 신규 72 모두 07:04 회차와 동일 집합·해당 없음). 169 유지.
  - 12/26 카카오 신규 5건(올가니카 클렌즈 주스 등) 해당 없음.
  - 12/19 10:00 네이버 2135506 푸드페스타 앵콜('다시보기', VOD_TO_LIVE) 제외 유지.
- build.py 재빌드, EMBEDDED == deals.json 확인.
