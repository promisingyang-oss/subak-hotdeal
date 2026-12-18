# 2026-12-19(토) 07시 오늘공구 수집 메모

- 소스: `https://www.09now.com/?sort=popular` (브라우저 DOM, 07:02~07:05 KST)
  - "지금 뜨는 공구" 40건 로드 후 "더 많은 공구는 휴대폰 앱에서 확인하세요"에서 목록 끝 확인.
  - 맨 위 "지하공 Pick"(졸리쇼즈 골라담기, DWEXkIskU6Y)은 Pick 카드라 인기순 목록에서 제외.
  - 각 카드의 `data-code`, `data-title`, `data-deadline`, `data-period`, `data-category-name`, `data-poster-url`을 읽고
    `data-period`·가격·할인율·카테고리를 `https://www.09now.com/dp/{code}`(web_fetch) 값과 대조(신규 9건 + 표본 8건 + 기간변경 1건 직접 대조, 전건 일치).
- 41~50위: `https://www.09now.com/?sort=popular&category=food` 식품 인기순 1~34위 중 일반 인기순과 겹치지 않는 상위 10건(식품 3위~12위).
  - 식품 1위 DXHi392iXkQ·2위 DXEkfoMEWPB는 일반 인기순에 이미 있어 제외.
- dp 페이지는 제목·진행자 아이디가 변조되어 내려옴(예: DXB4jTsT5yr → '컨템포 탈취제', DX8EGM6EAYG → '키친 엔 베스룸…', 진행자 `__snubble.hemy`).
  제목·순서·마감·진행자 표시명은 목록 DOM 값 사용, 09now 인스타 링크는 미사용.
- 인스타그램: 비로그인 접속 시 accounts/login 리다이렉트(브라우저로 확인) → 게시물(/p/, /reel/) 확인 불가. 프로필 링크 47건, 09now 폴백 3건.
  - 신규 확인: `@lee.cheon.couple`(이천쀼 leecheonbbu — 82market 공구 게시물, 12/17~12/20·55%·투앤티업+알루론산 앰플 일치),
    `@yj0421.0`(예준 — moade.app 셀러 페이지 표시명 일치, 최근 베이비북 공구 2026-12-09).
  - 폴백 3건: 뉴치트 쉐이크·배라맛 뉴치트 쉐이크(공지원), 다원몬테소리 원목 명칭 퍼즐(윤우) — 계정 미확인.
- 이미지: 50건 모두 `hit.09now.com/instagram/{code}/..._high.webp` HTTP HEAD 200 확인. DWnPt1Okdub만 `_high` 대신 원본 `carousel/0un.webp`(200).
- 직전(12/18 07시) 대비: 신규 9 · 제외 9 · 기간연장 1(사이즈고민없는⭐올핏 12/21→12/23, 카테고리 유아도서→홈인테리어) · 가격변동 0.
  - 제외 6건은 12/18 마감, 3건은 인기순 50건 밖(그중 킨즈 비지북은 새 코드 DXdHU-zCrQ9로 재진입, 우디푸디 주방놀이도 새 코드 DXA4yd8EauT로 재진입).
  - 오늘(12/19) 마감 1건: 블랙 프라이데이 2차(DXOq0sMmjJ6, 사이트 표기 "15시간뒤 마감" → 카드 표기 오늘마감/D-DAY).
