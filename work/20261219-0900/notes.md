# 2026-12-19 09:04 회차 작업 기록

- 순환 24건(2026-12-19 00:12 구간: 오늘의집 17 · G마켓 7) 전건 가격 유지·품절 0 → 교체 0.
  - 오늘의집 17건: curl_cffi chrome124 HTTP 200, sellingPrice/regularPrice 일치, isSoldOut false·isBuyable true (`verify_ohou.json`).
  - G마켓 7건: curl_cffi 3개 프로파일 403 → `web_fetch`로 확인. 전건 가격 유지. new-20261218-2 엘리펀트 유아욕조는 출발 문구가 '주말ㆍ공휴일로 12/21(월) 출발 예정'으로 바뀌어 condition 정정.
  - 쿠팡 대표 1건(curl_cffi chrome124·chrome110) 403(399바이트) → 즉시 중단.
  - checked 24건 2026-12-19 09:04로 갱신, updatedAt 2026-12-19T09:04:00+09:00. weekend·gonggu·lives 보존 확인.
  - addedAt 최고(最古) new-20261216-3·4 (12-16 21:11, 59.9h) → 72시간 미경과.
- 라이브: 지난 방송 0건 제거, 신규 0건(네이버 신규 42·카카오 신규 72 모두 08:02 회차와 동일 집합·해당 없음). 169 유지.
- build.py 재빌드, EMBEDDED == deals.json 확인.
