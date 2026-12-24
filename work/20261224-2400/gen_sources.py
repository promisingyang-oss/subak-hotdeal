# -*- coding: utf-8 -*-
import json, collections

W = '/workspace/subak-hotdeal/work/20261224-2400'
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

new_lives = [l for l in d['lives'] if l['id'] in m['added_lives']]
nl = []
for l in new_lives:
    nl.append(f"  - `{l['id']}` — {l['date']} {l['time']} 카카오 쇼핑라이브 「{l['title']}」 · 태그 `{l['tag']}` · {l['note'].split(' (12/25')[0]} · `{l['url']}`")
nl_txt = '\n'.join(nl)

sec = f"""
## {CHECKED} 00시 회차 — 순환 점검 27건 확인(27건 전원 유지: 가격 변동·품절·판매중지 0) · 72시간 도래 0 · 라이브 57→63(지난 방송 0 · 신규 6: 1/1~1/2 카카오 식품) · 쿠팡 403 유지 (`updatedAt` {STAMP})

00시 정기 순환 회차입니다(날짜가 12/25(금)로 바뀐 첫 회차). `weekend`(78건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261224-2400/deals.backup.2400_1224.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(점검 27건 전원 유지 · 교체 0). 작업 파일은 `work/20261224-2400/`(`targets.json` · `verify_ohou.py`·`.json`·`.log` · `pages/` · `coupang_probe.py`·`.log` · `apply_2400.py`·`.out` · `apply_meta.json` · `live/` 수집·diff 산출물)입니다.

### 1) 순환 점검 27건 — `checked` 2026-12-24 20:11 구간 27건 전체 (오늘의집 27)

- 대상: `checked`가 가장 오래된 20:11 구간의 **27건** 전체입니다 — {cat_count_txt}.
- **오늘의집 27건** (`curl_cffi` chrome124, `store.ohou.se/goods/{{id}}` 27/27 HTTP 200, HTML을 `work/20261224-2400/pages/`에 저장): 27건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 오차 1%p 이내), `goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`, HTML `품절` 문구 0건.
- 결과: **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0** → 27건 전원 유지, `sourceNote`에 `12/25 {HM} 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-25 {HM}로 갱신했습니다. `checked` 분포: 12/24 21:08 22 · 22:08 23 · 23:08 28 · 12/25 {HM} 27.

카테고리별 확인 27건(유지 27건):
{cat_lines}

### 2) 72시간 규칙 — 도래 0

- 처리 시각 {HM} 기준 `addedAt`이 72시간을 지난 상품은 **0건**입니다. 목록에서 가장 오래된 등록분은 2026-12-22 07:34의 `new-20261222-1`·`-2`(기저귀·물티슈)로, 도래 시각은 12/25 07:34입니다(현재 시각 기준 약 7시간 19분 남음). 그 다음은 12/25 15:06 `new-20261222-3` 등 12/22 등록분입니다.
- 교체 없음. `deals` 100건 구성 그대로.

### 3) 쿠팡 차단 시험

- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → 둘 다 **403**(399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).

### 4) 라이브 편성표 — 57→63 (지난 방송 0 · 신규 6)

- **지난 방송 제거 0건**: {HM} 기준 이미 시작한 방송이 없습니다. 가장 이른 방송은 12/25 10:00 네이버 「겨울 신상 칸쵸호빵」(`lv-20261225-2128764`)입니다.
- **수집**: {HM[:2]}시 무렵 날짜가 12/25로 바뀐 것에 맞춰 네이버 쇼핑라이브 캘린더(12/25~2027-01-02, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, CATEGORY-2·CATEGORY-7·ALL)를 새로 수집해 `lives`와 대조했습니다(`work/20261224-2400/live/`).
  - **네이버 신규 후보 21건**: 23시 회차(31건) 이후 새로 열린 것은 1건 — 1/1 20:00 `2125557` 「🐑01.01. 브랜드데이 새해 첫날 LIVE🐑」(덴프스, 비타민·유산균 → 건기식 제외). 나머지는 성인 건기식·다이어트·뷰티·커피·여행 등 종전 제외 기준에 해당해 추가 0건입니다.
  - **카카오 신규 후보 76건**: 23시 회차(77건) 이후 새로 열린 후보 18건 중 식품 방송 6건을 추가했습니다. 나머지 12건은 뷰티·테크·리빙·패션(슬룸·얼라인랩 마사지기, 미닉스 김냉&음처기, 모닝 커피머신, 마미케어 홈케어기기, 코코도르 탈취제, 오드뮤, 성분에디터·리베르·이너시아 등) 또는 건기식·프로틴(플라이밀 단백질 쉐이크, 바디프로젝트 유산균)으로 종전 기준대로 제외했습니다.
- **신규 추가 6건**:
{nl_txt}
- 결과: **63건**(네이버 33 · 카카오 30), 날짜별 12/25 2 · 12/26 2 · 12/27 5 · 12/28 17 · 12/29 22 · 12/30 7 · 12/31 2 · 1/1 3 · 1/2 3. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지. 신규 6건 모두 카카오 라이브 페이지 HTTP 200·이미지 HTTP 200 확인.

### 5) 결과 · 검증

- `deals` 100건(오늘의집 95 · 29CM 5), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.
- 유지 27건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 73건·기존 `lives` 57건·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일.
- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 63 · 주말 78 · 오늘공구 50 · `updatedAt` {STAMP}).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
"""

open(W + '/sources_section.md', 'w', encoding='utf-8').write(sec)
with open('/workspace/subak-hotdeal/SOURCES.md', 'a', encoding='utf-8') as f:
    f.write(sec)
print('written', len(sec), 'CHECKED', CHECKED)
