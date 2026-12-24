# -*- coding: utf-8 -*-
import json, collections

W = '/workspace/subak-hotdeal/work/20261224-2300'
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
        parts.append(f"`{x['id']}` {x['name']} (오늘의집) — {x['price']:,}원({x['was']:,}원·{x['disc']}%, {revtxt})")
    lines.append(f"- {cat} {len(xs)}건: " + ' · '.join(parts) + '.')
cat_lines = '\n'.join(lines)

cat_count = collections.Counter(x['cat'] for xs in groups.values() for x in xs)
cat_count_txt = ' · '.join(f'{k} {n}' for k, n in cat_count.items())
src_count = collections.Counter(x['source'] for xs in groups.values() for x in xs)
src_count_txt = ' · '.join(f'{k} {n}' for k, n in src_count.items())

sec = f"""
## {CHECKED} 23시 회차 — 순환 점검 28건 확인(28건 전원 유지: 가격 변동·품절·판매중지 0) · 72시간 도래 0 · 라이브 57 유지(지난 방송 0 · 신규 0) · 쿠팡 403 유지 (`updatedAt` {STAMP})

23시 정기 순환 회차입니다. `weekend`(78건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261224-2300/deals.backup.2300_1224.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(점검 28건 전원 유지 · 교체 0). 작업 파일은 `work/20261224-2300/`(`targets.json` · `verify_ohou.py`·`.json`·`.log` · `pages/` · `coupang_probe.py`·`.log` · `apply_2300.py`·`.out` · `apply_meta.json` · `live/` 수집·diff 산출물)입니다.

### 1) 순환 점검 28건 — `checked` 2026-12-24 19:11 구간 28건 전체 ({src_count_txt})

- 대상: `checked`가 가장 오래된 19:11 구간의 **28건** 전체입니다 — {cat_count_txt}.
- **오늘의집 28건** (`curl_cffi` chrome124, `store.ohou.se/goods/{{id}}` 28/28 HTTP 200, HTML을 `work/20261224-2300/pages/`에 저장): 28건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 오차 1%p 이내), `goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`, HTML `품절` 문구 0건.
- 결과: **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0** → 28건 전원 유지, `sourceNote`에 `12/24 {HM} 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-24 {HM}로 갱신했습니다. `checked` 분포: 12/24 20:11 27 · 21:08 22 · 22:08 23 · {HM} 28.

카테고리별 확인 28건(유지 28건):
{cat_lines}

### 2) 72시간 규칙 — 도래 0

- 처리 시각 {HM} 기준 `addedAt`이 72시간을 지난 상품은 **0건**입니다. 목록에서 가장 오래된 등록분은 2026-12-22 07:34의 `new-20261222-1`·`-2`(기저귀·물티슈)로, 도래 시각은 12/25 07:34입니다(현재 시각 기준 약 8시간 26분 남음). 그 다음은 12/25 15:06 `new-20261222-3` 등 12/22 등록분입니다.
- 교체 없음. `deals` 100건 구성 그대로.

### 3) 쿠팡 차단 시험

- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → 둘 다 **403**(399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).

### 4) 라이브 편성표 — 57 유지 (지난 방송 0 · 신규 0)

- **지난 방송 제거 0건**: {HM} 기준 이미 시작한 방송이 없습니다. 가장 이른 방송은 12/25 10:00 네이버 「겨울 신상 칸쵸호빵」(`lv-20261225-2128764`)입니다.
- **수집**: {HM[:2]}시 무렵 네이버 쇼핑라이브 캘린더(12/24~31, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, CATEGORY-2·CATEGORY-7·ALL)를 다시 수집해 `lives`와 대조했습니다(`work/20261224-2300/live/`).
  - 네이버 신규 후보 31건은 22시 회차 수집분과 id 집합이 **완전히 동일**해(추가 0 · 소멸 0) 새로 열린 후보가 0건입니다.
  - 카카오 신규 후보 77건도 22시 회차 수집분과 id 집합이 **완전히 동일**해(추가 0 · 소멸 0) 새로 열린 방송이 0건입니다. 신규 후보 중 시작 전 항목(건기식·뷰티·패션·여행·가전 등)은 종전 회차 기준대로 제외했습니다.
- 결과: **57건**(네이버 33 · 카카오 24), 날짜별 12/25 2 · 12/26 2 · 12/27 5 · 12/28 17 · 12/29 22 · 12/30 7 · 12/31 2. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지. 편성표 변동 없음.

### 5) 결과 · 검증

- `deals` 100건(오늘의집 95 · 29CM 5), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.
- 유지 28건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 72건·`lives` 57건·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일.
- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 57 · 주말 78 · 오늘공구 50 · `updatedAt` {STAMP}).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
"""

open(W + '/sources_section.md', 'w', encoding='utf-8').write(sec)
with open('/workspace/subak-hotdeal/SOURCES.md', 'a', encoding='utf-8') as f:
    f.write(sec)
print('written', len(sec))
