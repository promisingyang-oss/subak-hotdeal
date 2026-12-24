# -*- coding: utf-8 -*-
import json, collections

W = '/workspace/subak-hotdeal/work/20261224-1800'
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

sec = f"""
## {CHECKED} 18시 회차 — 순환 점검 22건 확인(22건 전원 유지: 가격 변동·품절·판매중지 0) · 72시간 도래 1건 교체(`new-20261221-11` → `new-20261224-12` 벨라이프 아기공룡 아동 슬리퍼 10,300원·53%) · 라이브 60 유지(지난 방송 1 제거: 18:00 네이버 해리포터x오설록 · 신규 1: 12/30 17:00 카카오 입술 이자카야 명란구이) · 쿠팡 403 유지 (`updatedAt` {STAMP})

18시 정기 순환 회차입니다. `weekend`(78건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261224-1800/deals.backup.1800_1224.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(점검 22건 전원 유지 · 72시간 도래 1건 교체).

### 1) 순환 점검 22건 — `checked` 2026-12-24 14:12 구간 22건 전체 (오늘의집 17 + 29CM 5)

- 대상: `checked`가 가장 오래된 14:12 구간의 **22건** 전체입니다 — 29CM 5건(`new-20261223-a1`~`a5`) + 오늘의집 17건. 구성은 키즈 17(29CM 5 포함) · 유아용품 5입니다.
- **오늘의집 17건** (`curl_cffi` chrome124, `store.ohou.se/goods/{{id}}` 17/17 HTTP 200, HTML을 `work/20261224-1800/pages/`에 저장): 17건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 오차 1%p 이내), `goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`, HTML `품절` 문구 0건.
- **29CM 5건** (`curl_cffi` chrome110, `www.29cm.co.kr/products/{{id}}` 5/5 HTTP 200, HTML을 `work/20261224-1800/pages/c29_*.html`에 저장): 5건 모두 `totalDiscountedItemPrice`·`consumerPrice`·`totalDiscountedRate`가 카드값과 일치(16,730·15,950·20,930·45,580·39,900원), `availability: InStock`, `optionStatusTypeName: SOLD_OUT` 0건, `품절` 문구 없음.
- 결과: **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0** → 22건 전원 유지, `sourceNote`에 `12/24 {HM} 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-24 {HM}로 갱신했습니다. `checked` 분포: 12/24 15:10 26 · 16:10 27 · 17:12 24 · {HM} 23(유지 22 + 교체 신규 1).

카테고리별 확인 22건(유지 22건):
{cat_lines}

### 2) 72시간 규칙 — 도래 1건 교체: `new-20261221-11` → `new-20261224-12`

- 처리 시각 {HM} 기준 `addedAt`이 72시간을 지난 상품은 **1건**입니다: `new-20261221-11` 코코베어 뽀글이 유아 귀달이 캡모자 205046(키즈 · 오늘의집 · 12,800원, addedAt 2026-12-21 18:04 → 18:04 도래). 내려서 같은 **키즈** 카테고리의 새 특가로 교체했습니다.
- 신규 `new-20261224-12` — **벨라이프 아기공룡 아동 슬리퍼 2size** (오늘의집, `https://store.ohou.se/goods/1924777`):
  - 정가 22,000원 → **10,300원(53%)** · 배송비 3,000원(50,000원 이상 무료배송·제주/도서산간 5,000원) · 옵션 150mm/190mm 2사이즈 · 국내생산(제조 주식회사 휴디자인) · 12/29(화) 이내 도착 예정 · 리뷰 33·스크랩 85.
  - 상품 페이지 HTTP 200, `sellingPrice` 10,300·`regularPrice` 22,000·`goodsStatus:"ON_SALE"`·`isSelling:true`·`isSoldOut:false`·`isBuyable:true`·HTML `품절` 문구 0. og:image `https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/168057535970560826.jpg?w=1200` HTTP 200·1200×1200(640px 이상).
  - 후보 검토: 13시 회차 오늘의집 키즈 검색 수집분(565건)에서 중복·무관 상품을 거른 8건을 상품 페이지로 검증(`work/20261224-1800/cand_check.json`·`.log`, 8건 모두 HTTP 200·ON_SALE·재고 있음). `3294422` 곰돌이 방울 털모자(74%·2,500원·리뷰 0·배송비 별도), `3210477` BAY-B 방한 털귀마개(50%·9,900원·리뷰 0), `2482468` 유아목도리(51%·2,900원·리뷰 0), `4358349`·`4071048` 오셀픽 키즈 잠옷(51%·23,900원·리뷰 0/3 — 잠옷 중복), `3250678` 누볼라 키즈 욕실화(55%·20,500원 — 욕실화 중복), `1939687` 아동 골지 양말(52%·4,700원 — 양말 중복)과 비교해, 기존 목록에 없는 슬리퍼이면서 리뷰 33·스크랩 85로 인기도가 확인되고 할인율 53%·1200px 이미지 기준을 충족하는 `1924777`을 선택했습니다.
- 다음 도래: 19:06 `new-20261221-12`·`-13` (다음 회차에서 교체 필요), 이후 12/25 새벽·오전(12/22 등록분) 순.

### 3) 쿠팡 차단 시험

- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → **403**(399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).

### 4) 라이브 편성표 — 60 → 60 (지난 방송 1 제거 · 신규 1건 추가)

- **지난 방송 제거 1건**: {HM} 기준 시작한 방송 `lv-20261224-2128758`(12/24 18:00 네이버 쇼핑라이브 「일상 속에 스며든 호그와트의 설렘 해리포터x오설록 한정 에디션」)을 제거했습니다. 다음 가장 이른 방송은 12/24 19:00 카카오 `lv-20261224-62789`(주세페주스티 발사믹식초)입니다.
- **수집**: {HM[:2]}시 무렵 네이버 쇼핑라이브 캘린더(12/24~31, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, CATEGORY-2·CATEGORY-7·ALL)를 수집해 `lives`와 대조했습니다(`work/20261224-1800/live/`).
  - 네이버 신규 후보 31건은 17시 회차 수집분(35건)과 대조해 17시 이후 새로 열린 후보가 0건입니다. 남은 후보 31건은 이미 시작(BLOCK·종료)된 방송이거나 17시 회차에서 검토한 종전 기준 외(건강·뷰티·다이어트·건기식·커피·프로틴·생활용품 등) 방송입니다.
  - 카카오 신규 후보 75건 중 17시 회차(73건) 이후 새로 열린 것은 2건입니다: `63250` 종근당건강 X 쟁쟁한특가(12/29 08:30, 건기식 → 제외) · `63388` 입술 이자카야 명란구이(12/30 17:00, 식품 → 추가). 나머지 후보는 뷰티·테크·여행·리빙·패션 또는 건기식·유산균·커피·이너뷰티·프로틴 등 종전 기준 외이며, 마른파이브 성인/키즈 보온내의는 종전 기준대로 제외했습니다.
  - 기존 `lives` 중 4건(`lv-20261228-2125593`·`lv-20261228-2141025`·`lv-20261229-2103303`·`lv-20261230-2138598` — 17시 회차에서 livebridge 페이지로 예약 확인한 5건 중 18:00 시작 1건 제외)이 dc:6·dc:2 타임라인에 나오지 않았으나 17시 회차 확인값 그대로 유지했습니다. 카카오 기존 항목 일부는 캘린더 문구가 개편됐으나(예: `lv-20261226-62709` 신세계푸드, `lv-20261227-63087` JTT김, `lv-20261228-62766` 이클립스&엠앤엠즈, `lv-20261229-63090` 켈로그 연말 특별 찬스) 일시·링크 변동이 없어 기존 제목을 유지했습니다.
- **신규 1건**:
  1. `lv-20261230-63388` — 카카오 쇼핑라이브, 2026-12-30 17:00, 「입술 이자카야 명란구이 3분완성!간편하게 데워드세요」 · 태그 `주문인증 라이브 단독 이벤트` · 입술 LIPSUL · `https://shoppinglive.kakao.com/live/63388` (HTTP 200) · 이미지 `https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261224172803_44980c18325a4182aeaf7db763b20f95.png?type=thumb&opt=R1080x1080` (HTTP 200, 2.5MB, 1080×1080). 카카오 캘린더(`liveStatus: BEFORE`, `liveType: PARTNERS`, 판매기간 12/30 17:00~2027-01-02 23:59)와 라이브 페이지 확인: 입술 이자카야 명란구이 140g + 청양마요소스 30g(버터구이 명란젓 선동) **11,900원**(판매중) · 배송비 3,000원 · `mainBenefit` 주문인증 라이브 단독 이벤트.
- 결과: **60건**(네이버 33 · 카카오 27), 날짜별 12/24 3 · 12/25 2 · 12/26 2 · 12/27 5 · 12/28 17 · 12/29 22 · 12/30 7 · 12/31 2. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지.

### 5) 결과 · 검증

- `deals` 100건(오늘의집 95 · 29CM 5), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.
- 유지 22건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 교체 1건(`new-20261221-11` → `new-20261224-12`) 외 나머지 77건·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일. 라이브는 지난 방송 1건 제거·신규 1건 추가 외 전 건 동일.
- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 60 · 주말 78 · 오늘공구 50 · `updatedAt` {STAMP}).
- 이 절이 이번 회차 확인 근거의 기록본입니다.
"""

open(W + '/sources_section.md', 'w', encoding='utf-8').write(sec)
print('written', len(sec))
