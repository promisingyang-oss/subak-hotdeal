# -*- coding: utf-8 -*-
import json, collections

W = '/workspace/subak-hotdeal/work/20261224-2000'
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

cat_count = collections.Counter(x['cat'] for xs in groups.values() for x in xs)
cat_count_txt = ' · '.join(f'{k} {n}' for k, n in cat_count.items())

sec = f"""
## {CHECKED} 20시 회차 — 순환 점검 27건 확인(27건 전원 유지: 가격 변동·품절·판매중지 0) · 72시간 도래 0 · 라이브 58 유지(지난 방송 0 · 신규 0) · 쿠팡 403 유지 (`updatedAt` {STAMP})

20시 정기 순환 회차입니다. `weekend`(78건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261224-2000/deals.backup.2000_1224.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(점검 27건 전원 유지 · 교체 0).

### 1) 순환 점검 27건 — `checked` 2026-12-24 16:10 구간 27건 전체 (오늘의집 27)

- 대상: `checked`가 가장 오래된 16:10 구간의 **27건** 전체입니다 — {cat_count_txt}.
- **오늘의집 27건** (`curl_cffi` chrome124, `store.ohou.se/goods/{{id}}` 27/27 HTTP 200, HTML을 `work/20261224-2000/pages/`에 저장): 27건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 오차 1%p 이내), `goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`, HTML `품절` 문구 0건.
- 결과: **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0** → 27건 전원 유지, `sourceNote`에 `12/24 {HM} 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-24 {HM}로 갱신했습니다. `checked` 분포: 12/24 17:12 22 · 18:10 23 · 19:11 28 · {HM} 27.

카테고리별 확인 27건(유지 27건):
{cat_lines}

### 2) 72시간 규칙 — 도래 0

- 처리 시각 {HM} 기준 `addedAt`이 72시간을 지난 상품은 **0건**입니다. 목록에서 가장 오래된 등록분은 2026-12-22 07:34의 `new-20261222-1`·`-2`(기저귀·물티슈)로, 도래 시각은 12/25 07:34입니다(현재 시각 기준 약 11시간 23분 남음). 그 다음은 12/25 15:06 `new-20261222-3` 등 12/22 등록분입니다.
- 교체 없음. `deals` 100건 구성 그대로.

### 3) 쿠팡 차단 시험

- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → **403**(399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).

### 4) 라이브 편성표 — 58 유지 (지난 방송 0 · 신규 0)

- **지난 방송 제거 0건**: {HM} 기준 시작한 방송이 없습니다. 가장 이른 방송은 12/24 20:30 카카오 `lv-20261224-62880`(밥도둑밑반찬12종 / 한국인밥상필수)으로 아직 시작 전입니다.
- **수집**: {HM[:2]}시 무렵 네이버 쇼핑라이브 캘린더(12/24~31, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, CATEGORY-2·CATEGORY-7·ALL)를 다시 수집해 `lives`와 대조했습니다(`work/20261224-2000/live/`).
  - 네이버 신규 후보 31건은 19시 회차 수집분(31건)과 완전히 동일해 19시 이후 새로 열린 후보가 0건입니다. 그중 시작 전(20:10 이후) 후보는 건강기능식품·뷰티·기타 방송으로, 예고 페이지를 열어 확인한 결과 대상 밖입니다 — `2107794`·`2107797`·`2107800` 헬스헬퍼 스토어(건강기능식품) · `2096974` 닥터프로그램([블루밍] GOODBYE 2026) · `2138859` 하루틴 리포좀비타민C · `2086918` 덴프스(유산균). 나머지 20:50 이전 후보들은 이미 시작(BLOCK)된 방송이거나 종전 회차에서 검토한 기준 외(건기식·커피·프로틴·뷰티 등) 방송입니다.
  - 카카오 신규 후보는 19시 회차 74건 → 이번 76건이며, 새로 늘어난 2건은 19:00 시작으로 ON_AIR 전환된 돌체구스토(테크)·슬룸 마사지기(리빙)입니다. 시작 전 후보 중 눈에 띄는 마른파이브 성인/키즈 보온내의(12/29 08:30)·위글위글 라운지 로브/파자마(12/28 19:00)·터치그라운드 패딩슈즈(12/25 22:30 등)는 패션 카테고리, 생유산균 코어100(12/30 20:30)·뉴케어(12/30 11:30)·CJ웰케어(12/29 20:30)·정관장(12/28 08:30)은 건강기능식품·영양 식품으로 종전 회차 기준대로 제외했습니다.
- 결과: **58건**(네이버 33 · 카카오 25), 날짜별 12/24 1 · 12/25 2 · 12/26 2 · 12/27 5 · 12/28 17 · 12/29 22 · 12/30 7 · 12/31 2. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지.

### 5) 결과 · 검증

- `deals` 100건(오늘의집 95 · 29CM 5), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.
- 유지 27건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 73건·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일. 라이브 58건은 백업과 전 건 동일.
- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 58 · 주말 78 · 오늘공구 50 · `updatedAt` {STAMP}).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
"""

open(W + '/sources_section.md', 'w', encoding='utf-8').write(sec)
print('written', len(sec))
