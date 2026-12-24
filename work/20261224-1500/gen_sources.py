# -*- coding: utf-8 -*-
import json, collections

W = '/workspace/subak-hotdeal/work/20261224-1500'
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
## {CHECKED} 15시 회차 — 순환 점검 26건 확인(26건 전원 유지: 가격 변동·품절·판매중지 0) · 72시간 도래 0 · 라이브 54→55(지난 방송 0 · 신규 1: 12/28 10:00 네이버 삼다수X광동 연말감사제) · 쿠팡 403 유지 (`updatedAt` {STAMP})

15시 정기 순환 회차입니다. `weekend`(78건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261224-1500/deals.backup.1500_1224.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(점검 26건 전원 유지 · 교체 0건).

### 1) 순환 점검 26건 — `checked` 2026-12-24 11:16 구간 26건 전체 (오늘의집 26)

- 대상: `checked`가 가장 오래된 11:16 구간의 **26건** 전체입니다(오늘의집 26건, 29CM 0건). 11시 회차에서 `new-20261223-b6`을 판매중지로 교체해 새로 들어온 `new-20261224-5`(매일유업 상하치즈 유기농 어린이고칼슘치즈)도 이 구간에 포함돼 함께 점검했습니다.
- **오늘의집 26건** (`curl_cffi` chrome124, `store.ohou.se/goods/{{id}}` 26/26 HTTP 200, HTML을 `work/20261224-1500/pages/`에 저장): 26건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 오차 1%p 이내), `goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`, HTML `품절` 문구 0건.
- 결과: **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0** → 26건 전원 유지, `sourceNote`에 `12/24 {HM} 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-24 {HM}로 갱신했습니다. `checked` 분포: 12/24 12:15 27 · 13:19 25 · 14:12 22 · {HM} 26.

카테고리별 확인 26건(유지 26건):
{cat_lines}

### 2) 72시간 규칙 — 도래 0건 (교체 없음)

- 처리 시각 {HM} 기준 `addedAt`이 72시간을 지난 상품은 **0건**입니다. 가장 오래된 등록분은 `new-20261221-11`(addedAt 2026-12-21 18:04, 도래 18:04)이고 `new-20261221-12`·`-13`(2026-12-21 19:06, 도래 19:06)이 뒤를 잇습니다. 가격 인상·품절·판매중지 항목도 없어 교체는 없었습니다.
- 다음 도래: 18:04 `new-20261221-11`, 19:06 `new-20261221-12`·`-13`, 이후 12/25 새벽·오전(12/22 등록분) 순.

### 3) 쿠팡 차단 시험

- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → **403**(399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).

### 4) 라이브 편성표 — 54 → 55 (지난 방송 0 · 신규 1건 추가)

- **지난 방송 제거 0건**: {HM} 기준 시작한 방송은 없습니다. 가장 이른 방송은 12/24 18:00 네이버 `lv-20261224-2128758`(해리포터x오설록)입니다.
- **수집**: {HM[:2]}시 무렵 네이버 쇼핑라이브 캘린더(12/24~31, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, CATEGORY-2·CATEGORY-7·ALL)를 수집해 `lives`와 대조했습니다.
  - 네이버 신규 후보 32건 중 14시 회차 이후 새로 열린 것은 3건입니다: ① 12/24 14:00 유아내복 방송(`2105372`, 이미 ONAIR로 시작·제외) ② 12/28 10:00 「삼다수X광동 🎄26년 연말감사제, 1시간 최대 혜택🎄」(`2130855`, dc:2 푸드) ③ 12/29 19:00 「새해 운동 목표 세우기‼️ 올프로틴 버라이어티팩 모음전🎁」(`2130658`, 대상웰라이프 본사쇼핑몰 단백질 건기식 → 종전 기준대로 제외). 나머지는 이미 시작(BLOCK) 또는 종전 기준상 해당 없는 건강·뷰티·다이어트 방송입니다.
  - 카카오 신규 73건 중 14시 회차 이후 새로 열린 후보는 0건입니다(기존 후보는 뷰티·테크·여행·리빙·패션 또는 건기식·유산균·커피·이너뷰티·프로틴 등으로 해당 없음, 마른파이브 성인/키즈 보온내의는 종전 기준대로 제외).
- **신규 1건**: `lv-20261228-2130855` — 네이버 쇼핑라이브, 2026-12-28 10:00, 「삼다수X광동 🎄26년 연말감사제, 1시간 최대 혜택🎄」 · 태그 `장바구니 쿠폰(최대 5%) · 구매 인증 NPAY 1,000원(40명)·카피바라 가방(5명)` · 광동제약 직영스토어 · 삼다수&음료 2026 광동 연말감사제(가격 방송 중 공개) · `https://shoppinglive.naver.com/livebridge/2130855` (HTTP 200) · 이미지 `https://g-selected.pstatic.net/MjAyNjEyMjRfNzQg/MDAxNzk4MDc5MTM4ODEy.KFj39Vbo9mVKrigxZgAUdXolT3gB_h9VQYtorbqHUq4g.qYcxXCMtJJPG4Dw0MaWldkPNKQgTErRd7j6Fsy2rzE8g.JPEG/image.jpg?type=w600_q90` (HTTP 200, 65KB JPEG). 페이지 확인: 광고 제목 `[삼다수X광동] 🎄2026 연말감사제, 올해 마지막 특가🎄`, desc `광동 삼다수&음료 / 2026 광동 연말감사제 START! / 라이브 쿠폰 장바구니 쿠폰(최대 5%) / 구매 인증 NPAY 1000원(40명)·삼다수 구매 인증 카피바라 가방(5명)`, 예고 승인 `2026-12-24T14:40:19`.
- 결과: **55건**(네이버 29 · 카카오 26), 날짜별 12/24 4 · 12/25 2 · 12/26 2 · 12/27 5 · 12/28 16 · 12/29 20 · 12/30 5 · 12/31 1. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지.

### 5) 결과 · 검증

- `deals` 100건(오늘의집 95 · 29CM 5), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.
- 유지 26건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 74건·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일. 라이브는 `lv-20261228-2130855` 추가 외 전 건 동일.
- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 55 · 주말 78 · 오늘공구 50 · `updatedAt` {STAMP}).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
"""

open(W + '/sources_section.md', 'w', encoding='utf-8').write(sec)
print('written', len(sec))
