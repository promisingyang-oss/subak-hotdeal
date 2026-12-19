
### 5) 무결성 · 시각 · 배포

- 건수: **deals 100 · lives 161 · weekend 55 · gonggu 50**. 각 배열 `id` 중복 0 · deals·lives·weekend `url` 중복 0 · gonggu `code` 중복 0 · 필수 필드 누락 0.
  - 오늘공구 `url`은 같은 진행자의 여러 공구가 인스타그램 프로필 주소를 공유하는 것이 링크 규칙상 정상입니다(09now 폴백 3건은 전부 고유). 게시물 직링크는 이번 회차 0건입니다.
  - 핫딜 구성: 판매처 오늘의집 78 · G마켓 12 · 29CM 10(쿠팡 0건) / 카테고리 키즈 26 · 기저귀·물티슈 14 · 유아용품 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. 상품 이미지 100/100 · `price >= was` 0 · 할인율 산식 불일치 0.
  - 라이브 구성: 네이버 110 · 카카오 51, 날짜별 12/20 14 · 12/21 48 · 12/22 47 · 12/23 25 · 12/24 19 · 12/25 2 · 12/26 2 · 12/27 4. 이미지 161/161 · url 중복 0.
  - 주말 구성: 전시·체험 21 · 팝업 16 · 겨울축제 8 · 도서관·박물관 6 · 공원·자연 4. 신규 10건(wk-58~67) 이미지 실물 확인 · 기존 9건(wk-26·28·34·36·39·40·41·42·43)은 직전 회차와 동일하게 image `""`.
- **시각 정합성**: 통합 실행 시각은 **2026-12-20 07:16 (KST)**. 초안의 `weekendUpdatedAt`(07:13)과 `gongguUpdatedAt`·`gongguLinkCheckedAt`(07:08)은 모두 통합 시각 이전의 실제 확인 시각이라 미래가 아닙니다. `updatedAt`은 관례대로 통합 시각 **`2026-12-20T07:16:00+09:00`** 으로 기록했고, `weekendUpdatedAt` 07:13 · `gongguUpdatedAt`·`gongguLinkCheckedAt` 07:08은 실제 확인 시각 그대로 두었습니다. 전 항목 `checked`·`addedAt`·본문 시각 문구에 **미래 시각 0**(통합 스크립트에서 기계 검증).
- `cd subak-hotdeal && python3 build.py` → `index.html` 내장 `EMBEDDED` 갱신(딜 100건 · 확인 2026-12-20T07:16:00+09:00). 내장 `EMBEDDED`와 `deals.json` **완전 일치(JSON 동등) 확인**.
- 초안·작업 파일은 `work/20261220-0700/`(merge_1220.py·merge.out·build_draft.py·build_gonggu.py·notes.md·deals.backup.0700_1220.json·gonggu_table.md·live/·pages/ 등)와 `work/draft_part1.json`·`work/draft_gonggu.json`(병합 원본)으로 정리했고, `work/*/pages/` 안의 임시 HTML·이미지는 배포 대상이 아닙니다(`.gitignore`: `work/*/pages/`).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
