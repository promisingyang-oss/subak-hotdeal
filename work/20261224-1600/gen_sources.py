# -*- coding: utf-8 -*-
import json, collections

W = '/workspace/subak-hotdeal/work/20261224-1600'
d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
v = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
m = json.load(open(W + '/apply_meta.json', encoding='utf-8'))
CHECKED = m['checked']
STAMP = m['stamp']
HM = CHECKED[11:]

groups = collections.OrderedDict()
for i in m['kept']:
    x = next(x for x in d['deals'] if x['id'] == i)
    groups.setdefault(x['cat'], []).append(x)

lines = []
for cat, xs in groups.items():
    parts = []
    for x in xs:
        rv = int(v[x['id']]['rev'])
        revtxt = f"리뷰 {rv:,}" if rv else "리뷰 0"
        parts.append(f"`{x['id']}` {x['name']} — {x['price']:,}원({x['was']:,}원·{x['disc']}%, {revtxt})")
    lines.append(f"- {cat} {len(xs)}건: " + ' · '.join(parts) + '.')
cat_lines = '\n'.join(lines)

sec = f"""
## {CHECKED} 16시 회차 — 순환 점검 27건 확인(27건 전원 유지: 가격 변동·품절·판매중지 0) · 72시간 도래 0 · 라이브 55→56(지난 방송 0 · 신규 1: 12/28 11:00 네이버 제스프리 썬골드키위 라이브) · 쿠팡 403 유지 (`updatedAt` {STAMP})

16시 정기 순환 회차입니다. `weekend`(78건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261224-1600/deals.backup.1600_1224.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(점검 27건 전원 유지 · 교체 0건).

### 1) 순환 점검 27건 — `checked` 2026-12-24 12:15 구간 27건 전체 (오늘의집 27)

- 대상: `checked`가 가장 오래된 12:15 구간의 **27건** 전체입니다(오늘의집 27건, 29CM 0건). 구성은 음료·유제품 7 · 분유·이유식 7 · 냉동·간편식 7 · 과일·채소 4 · 유아용품 1 · 기저귀·물티슈 1입니다.
- **오늘의집 27건** (`curl_cffi` chrome124, `store.ohou.se/goods/{{id}}` 27/27 HTTP 200, HTML을 `work/20261224-1600/pages/`에 저장): 27건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 오차 1%p 이내), `goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`, HTML `품절` 문구 0건.
- 결과: **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0** → 27건 전원 유지, `sourceNote`에 `12/24 {HM} 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-24 {HM}로 갱신했습니다. `checked` 분포: 12/24 13:19 25 · 14:12 22 · 15:10 26 · {HM} 27.

카테고리별 확인 27건(유지 27건):
{cat_lines}

### 2) 72시간 규칙 — 도래 0건 (교체 없음)

- 처리 시각 {HM} 기준 `addedAt`이 72시간을 지난 상품은 **0건**입니다. 가장 오래된 등록분은 `new-20261221-11`(addedAt 2026-12-21 18:04, 도래 18:04)이고 `new-20261221-12`·`-13`(2026-12-21 19:06, 도래 19:06)이 뒤를 잇습니다. 가격 인상·품절·판매중지 항목도 없어 교체는 없었습니다.
- 다음 도래: 18:04 `new-20261221-11`, 19:06 `new-20261221-12`·`-13`, 이후 12/25 새벽·오전(12/22 등록분) 순.

### 3) 쿠팡 차단 시험

- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → **403**(399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).

### 4) 라이브 편성표 — 55 → 56 (지난 방송 0 · 신규 1건 추가)

- **지난 방송 제거 0건**: {HM} 기준 시작한 방송은 없습니다. 가장 이른 방송은 12/24 18:00 네이버 `lv-20261224-2128758`(해리포터x오설록)입니다.
- **수집**: {HM[:2]}시 무렵 네이버 쇼핑라이브 캘린더(12/24~31, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, CATEGORY-2·CATEGORY-7·ALL)를 수집해 `lives`와 대조했습니다.
  - 네이버 신규 후보 32건 중 15시 회차 이후 새로 열린 것은 1건입니다: 12/28 11:00 「제스프리 썬골드키위, 2026년 마지막 라이브💖 UP TO 27%💖」(`2141601`, dc:2 푸드 → 신규 포함). 나머지 후보는 이미 시작(BLOCK) 또는 종전 기준상 해당 없는 건강·뷰티·다이어트·건기식 방송입니다(15시 회차에서 포함한 `2130855` 삼다수X광동은 이미 목록에 반영).
  - 카카오 신규 73건 중 15시 회차 이후 새로 열린 후보는 0건입니다(기존 후보는 뷰티·테크·여행·리빙·패션 또는 건기식·유산균·커피·이너뷰티·프로틴 등으로 해당 없음, 마른파이브 성인/키즈 보온내의는 종전 기준대로 제외).
- **신규 1건**: `lv-20261228-2141601` — 네이버 쇼핑라이브, 2026-12-28 11:00, 「제스프리 썬골드키위, 2026년 마지막 라이브💖 UP TO 27%💖」 · 태그 `라이브 단독 특가 최대 27% · 알림받기 1,000원 쿠폰(1만원 이상) · 키위 구매 시 미니 물티슈·친환경 키위 스푼 증정` · 미래 MARKET · `https://shoppinglive.naver.com/livebridge/2141601` (HTTP 200) · 이미지 `https://g-selected.pstatic.net/MjAyNjEyMjNfMTE1/MDAxNzk4MDEyMTQxODQw.mePV_wJ_kr-YPNWjM5k9Jtd7OnfZiW6iNhSnH8_0u34g.4w9pRwYhm0APvzNVonS1t0v5RQE3bOXNrFSig0tq6aQg.JPEG/image.jpg?type=w600_q90` (HTTP 200, 57KB JPEG). 예고 페이지(승인 `2026-12-24T15:47:46`, `landingBtn` 미래MARKET 바로가기)와 예고 포스터(본문배너 900×9,233) 판독: `12월 28일(월) 오전 11시`, 라이브 방송 구매 혜택 — ① `#신선식품 #안전배송` ② 라이브 단독 특가 최대 할인 **27%**(쿠폰 적용 시) ③ 알림받기 **1,000원 쿠폰**(1만원 이상 구매 시), 제스프리 키위 구매 시 라이브 단독 사은품 `미니 물티슈(20개입)`·`친환경 키위 스푼`(선물세트 대상 제외·키위 외 품목 제외), 구매인증 이벤트 `N페이 포인트 10,000원(3명)`·`배달의민족 모바일상품권 5,000원(3명)`·`베스킨라빈스 싱글킹 아이스크림(5명)`·소통 이벤트 `메가 아메리카노 모바일쿠폰(5명)`. 상품가는 방송 중 공개.
- 결과: **56건**(네이버 30 · 카카오 26), 날짜별 12/24 4 · 12/25 2 · 12/26 2 · 12/27 5 · 12/28 17 · 12/29 20 · 12/30 5 · 12/31 1. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지.

### 5) 결과 · 검증

- `deals` 100건(오늘의집 95 · 29CM 5), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.
- 유지 27건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 73건·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일. 라이브는 `lv-20261228-2141601` 추가 외 전 건 동일.
- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 56 · 주말 78 · 오늘공구 50 · `updatedAt` {STAMP}).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
"""

open(W + '/sources_section.md', 'w', encoding='utf-8').write(sec)
print('written', len(sec))
