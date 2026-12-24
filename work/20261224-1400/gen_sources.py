# -*- coding: utf-8 -*-
import json, collections

W = '/workspace/subak-hotdeal/work/20261224-1400'
d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
v = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))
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
        if x['source'] == '오늘의집':
            rv = int(v[x['id']]['rev'])
            revtxt = f"리뷰 {rv:,}" if rv else "리뷰 0"
        else:
            pid = x['url'].split('/products/')[1]
            r29 = v29[pid].get('reviews')
            if r29 is not None:
                revtxt = f"리뷰 {int(r29):,}({v29[pid].get('rating')})"
            else:
                revtxt = "리뷰 없음"
        parts.append(f"`{x['id']}` {x['name']} — {x['price']:,}원({x['was']:,}원·{x['disc']}%, {revtxt})")
    lines.append(f"- {cat} {len(xs)}건: " + ' · '.join(parts) + '.')
cat_lines = '\n'.join(lines)

oh_cnt = sum(1 for i in m['kept'] if next(x for x in d['deals'] if x['id'] == i)['source'] == '오늘의집')
c29_cnt = sum(1 for i in m['kept'] if next(x for x in d['deals'] if x['id'] == i)['source'] == '29CM')

sec = f"""
## {CHECKED} 14시 회차 — 순환 점검 22건 확인(22건 전원 유지: 가격 변동·품절·판매중지 0) · 72시간 도래 0 · 라이브 54 유지(지난 방송 1건 제거 · 신규 1: 카카오 월간제철 제주 노지감귤) · 쿠팡 403 유지 (`updatedAt` {STAMP})

14시 정기 순환 회차입니다. `weekend`(78건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261224-1400/deals.backup.1400_1224.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(점검 22건 전원 유지 · 교체 0건).

### 1) 순환 점검 22건 — `checked` 2026-12-24 10:13 구간 남은 22건 전체 (오늘의집 17 + 29CM 5)

- 대상: `checked`가 가장 오래된 10:13 구간의 남은 **22건** 전체입니다(17건 오늘의집 + 5건 29CM `new-20261223-a1`~`a5`). 13시 회차에서 이 구간 중 6건(`new-20261223-a6`~`a11`)을 먼저 점검했고, 이번에 남은 22건을 모두 점검해 10:13 구간을 마무리했습니다.
- **오늘의집 17건** (`curl_cffi` chrome124, `store.ohou.se/goods/{{id}}` 17/17 HTTP 200, HTML을 `work/20261224-1400/pages/`에 저장): 17건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 오차 1%p 이내), `goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`, HTML `품절` 문구 0건.
- **29CM 5건** (`curl_cffi` chrome110, `www.29cm.co.kr/products/{{id}}` 5/5 HTTP 200, HTML을 `work/20261224-1400/pages/c29_*.html`에 저장): 5건 모두 `totalDiscountedItemPrice`·`consumerPrice`·`totalDiscountedRate`가 카드값과 일치, `availability: InStock`, `optionStatusTypeName: SOLD_OUT` 0건, `품절` 문구 없음.
- 결과: **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0** → 22건 전원 유지, `sourceNote`에 `12/24 {HM} 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-24 {HM}로 갱신했습니다. `checked` 분포: 12/24 11:16 26 · 12:15 27 · 13:19 25 · {HM} 22.

카테고리별 확인 22건(유지 22건):
{cat_lines}

### 2) 72시간 규칙 — 도래 0건 (교체 없음)

- 처리 시각 {HM} 기준 `addedAt`이 72시간을 지난 상품은 **0건**입니다. 가장 오래된 등록분은 `new-20261221-11`(addedAt 2026-12-21 18:04, 도래 18:04)이고 `new-20261221-12`·`-13`(2026-12-21 19:06, 도래 19:06)이 뒤를 잇습니다. 가격 인상·품절·판매중지 항목도 없어 교체는 없었습니다.
- 다음 도래: 18:04 `new-20261221-11`, 19:06 `new-20261221-12`·`-13`, 이후 12/25 새벽·오전(12/22 등록분) 순.

### 3) 쿠팡 차단 시험

- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → **403**(399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).

### 4) 라이브 편성표 — 54 유지 (지난 방송 1건 제거 · 신규 1건 추가)

- **지난 방송 제거 1건**: {HM} 기준 시작한 방송 `lv-20261224-2105372`(네이버, 12/24 14:00 「❄️겨울 유아내복 최대37%+무배🔥1등 가성비 맛집❄️」, `shoppinglive.naver.com/livebridge/2105372`)을 제거했습니다. 다음으로 이른 방송은 12/24 18:00 네이버 `lv-20261224-2128758`(해리포터x오설록)입니다.
- **수집**: {HM[:2]}시 무렵 네이버 쇼핑라이브 캘린더(12/24~31, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, CATEGORY-2·CATEGORY-7·ALL)를 수집해 `lives`와 대조했습니다.
  - 네이버 신규 후보 29건 중 13시 회차 이후 새로 열린 것은 3건(12/28~29 닥터린·뉴트리원 건강기능식품)이고 나머지는 이미 시작(BLOCK) 또는 종전 기준상 육아·키즈·식료품에 해당하지 않는 건강·뷰티·다이어트 방송(비에날몰·CJ웰케어·유한양행·MAXCUT·에센티아팩토리 커피 등) → **해당 없음**.
  - 카카오 신규 74건(대부분 향후) 중 **12/29 19:00 식품 「2026년 제주 노지감귤 제주 서귀포 산지직송~!」(`liveContentId 63370`, 월간제철)** 1건을 신규 추가했습니다. 그 외는 뷰티·테크·여행·리빙·패션 또는 건기식·유산균·커피·이너뷰티·프로틴 등으로 해당 없음(마른파이브 성인/키즈 보온내의는 종전 기준대로 제외).
- **신규 1건**: `lv-20261229-63370` — 카카오 쇼핑라이브, 2026-12-29 19:00, 「2026년 제주 노지감귤 제주 서귀포 산지직송~!」 · 태그 `구매 인증 이벤트!!` · 대표 상품 `제주 서귀포 노지조생 감귤 3kg 소과/로열과 산지 직송 당도 선별 랜덤과 5kg 등 17,900원 · 무료배송` · `https://shoppinglive.kakao.com/live/63370` (HTTP 200) · 이미지 `https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261224131319_a69207b01f7d40eaa62cf293c61e608a.jpg?type=thumb&opt=R1080x1080` (HTTP 200).
- 결과: **54건**(네이버 28 · 카카오 26), 날짜별 12/24 4 · 12/25 2 · 12/26 2 · 12/27 5 · 12/28 15 · 12/29 20 · 12/30 5 · 12/31 1. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지.

### 5) 결과 · 검증

- `deals` 100건(오늘의집 95 · 29CM 5), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.
- 유지 22건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 78건·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일. 라이브는 `lv-20261224-2105372` 제거 + `lv-20261229-63370` 추가 외 전 건 동일.
- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 54 · 주말 78 · 오늘공구 50 · `updatedAt` {STAMP}).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
"""

open(W + '/sources_section.md', 'w', encoding='utf-8').write(sec)
print('written', len(sec), 'oh', oh_cnt, '29cm', c29_cnt)
