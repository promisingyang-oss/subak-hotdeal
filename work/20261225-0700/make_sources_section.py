#!/usr/bin/env python3
"""2026-12-25 07시 SOURCES.md 절 생성 — deals.json(병합 후) + 초안에서 값을 읽어 만든다."""
import json
import os
from collections import Counter
from urllib.parse import urlparse
from PIL import Image

D = "work/20261225-0700"
merged = json.load(open("deals.json", encoding="utf-8"))
d1 = json.load(open("work/draft_part1.json", encoding="utf-8"))
d2 = json.load(open("work/draft_gonggu.json", encoding="utf-8"))
bak = json.load(open(f"{D}/deals.backup.0700_1225.json", encoding="utf-8"))
gping = json.load(open(f"{D}/image_check.json", encoding="utf-8"))

UPD = merged["updatedAt"]
MERGE_HM = UPD[11:16]


def esc(s):
    return str(s).replace("|", "\\|")


# ---- header ----
lines = []
lines.append(
    "## 2026-12-25 07:00 네 탭 전체 갱신 — 핫딜 100 유지(45건 확인 · 72시간 도래 2건 교체 · 가격 변동 0 · 쿠팡 403 중단) · "
    "라이브 63 유지(신규 0 · 제거 0) · 주말 78 → 83(제거 0 · 신규 5: wk-99~103 · 재확인 77 · wk-26 403 유지) · "
    "**오늘공구 50건 새 수집**(인기순 39 + 식품 인기순 11, 신규 13 · 제외 13 · 기간연장 3 · 가격 변동 0 · 오늘마감 8 · 오픈예정 5 · 인스타 프로필 50 · 09now 0) "
    "(핫딜 100 · 라이브 63 · 주말 83 · 오늘공구 50) (`updatedAt` %s)" % UPD
)
lines.append("")
lines.append(
    "07:00 전체 갱신 회차입니다. 초안 `work/draft_part1.json`(핫딜·라이브·주말)과 `work/draft_gonggu.json`(오늘공구)을 "
    "`work/20261225-0700/merge_1225.py`로 통합해 `deals.json`에 반영했습니다. 직전 배포본 백업 "
    "`work/20261225-0700/deals.backup.0700_1225.json`(통합 전 `deals.json`과 동일). "
    "라이브 63건은 이미 날짜·시각 오름차순으로 정렬돼 있어 수정 없이 그대로 통합했습니다."
)
lines.append("")

# ---- 1) deals ----
lines.append("### 1) 핫딜 — 100건 유지 (**72시간 도래 2건 교체 · 가격 변동 0 · 품절 0**), 오늘의집 95 · 29CM 5 = 45건 확인 / 쿠팡은 403으로 중단")
lines.append("")
lines.append(
    "- **순환 구간 2개 = 45건 확인**: `checked` 가장 오래된 두 구간 `2026-12-24 21:08` 22건(오늘의집 17 · 29CM 5)과 "
    "`2026-12-24 22:08` 23건(오늘의집 23)을 실제 상품 페이지로 확인 → 가격 변동·품절 0 → `checked` **2026-12-25 07:26**로 갱신(45건)."
)
lines.append(
    "  - 오늘의집 40건 — `curl_cffi chrome124`로 `store.ohou.se/goods/{id}` 상품 페이지 HTTP 200 · "
    "`sellingPrice`·`regularPrice`·`isSoldOut=false`·`isBuyable=true`·`goodsStatus: \"ON_SALE\"`·`isSelling: true` 전건 일치 확인 → 유지."
)
lines.append("  - 29CM 5건 — `curl_cffi chrome110` 상품 페이지 200, 화면 표시가·정가 일치, InStock·품절 옵션 0·품절 표기 없음 → 유지.")
lines.append(
    "- **쿠팡 — 대표 1건 시험 후 차단 지속으로 중단**: `https://www.coupang.com/vp/products/6904721397`을 "
    "curl_cffi chrome124·chrome110으로 열어 **403 Access Denied** → 추가 시도 없이 중단. **쿠팡 항목 현재 0건**."
)
lines.append(
    "- **72시간 경과 2건 교체**(`addedAt` 기준): `new-20261222-1`·`new-20261222-2`(addedAt 2026-12-22 07:34, 오늘 07:34 도달 예정)을 같은 기저귀·물티슈 카테고리 새 특가로 대체했습니다."
)
repl = {x["id"]: x for x in merged["deals"]}
old = {x["id"]: x for x in bak["deals"]}
lines.append(
    "  - `new-20261225-1` **베베앙 아기물티슈 [10+10팩] 프리미엄 73평량 클래스 캡형 70매 20팩** — 77,960 → 36,700원(52%), 70매×20팩(1,400매)·1매당 26원, 무료배송(제주/도서 3,000원), 평점 4.9·리뷰 20,519·구매 4위 물티슈 순위, `https://store.ohou.se/goods/2180249`, 이미지 HTTP 200·1000×1000 (`new-20261222-1` 스마트에코 비바체 대용량 100매 20팩 캡형 아기물티슈 30,000원 대체)."
)
lines.append(
    "  - `new-20261225-2` **킨도 오슬림 에어쿨쿨 팬티형 4단계 ~ 7단계 1BOX(4팩)** — 94,000 → 66,300원(29%), 1팩당 16,575원, 무료배송(제주/도서 5,000원), 평점 4.9·리뷰 256·구매 13위 일회용·수영장기저귀 순위, `https://store.ohou.se/goods/4331901`, 이미지 HTTP 200·1200×1200 (`new-20261222-2` OLOLA 오로라 전품목 팬티/밴드형 낮밤기저귀 4+4팩(총8팩) 골라담기 73,800원 대체)."
)
lines.append("  - 제외 후보: 킨도 오슬림 베베가드 팬츠(`4137121`)는 이미지가 500×500으로 640px 미만이라 제외.")
lines.append(
    "- **다음 72시간 도래**: `new-20261222-3`(12-22 15:06 → 15:06), `new-20261222-4`·`-5`(21:09), `new-20261222-6`·`-7`(22:09)."
)
chk = Counter(x["checked"] for x in merged["deals"])
lines.append(
    "- `checked` 분포: **12-25 07:26 = %d** / 12-24 23:08 = %d / 12-25 00:15 = %d (합 100) · 미래 시각 0 · id·url·상품명 중복 0 · 이미지 100/100 · `price >= was` 0 · 할인율 산식 불일치 0."
    % (chk["2026-12-25 07:26"], chk["2026-12-24 23:08"], chk["2026-12-25 00:15"])
)
src = Counter(x["source"] for x in merged["deals"])
cat = Counter(x["cat"] for x in merged["deals"])
lines.append(
    "- 구성: 판매처 오늘의집 %d · 29CM %d (쿠팡 0건) / 카테고리 키즈 %d · 유아용품 %d · 기저귀·물티슈 %d · 간식 %d · 음료·유제품 %d · 과일·채소 %d · 분유·이유식 %d · 냉동·간편식 %d."
    % (src["오늘의집"], src["29CM"], cat["키즈"], cat["유아용품"], cat["기저귀·물티슈"], cat["간식"], cat["음료·유제품"], cat["과일·채소"], cat["분유·이유식"], cat["냉동·간편식"])
)
lines.append("")

# ---- 2) lives ----
ld = Counter(x["date"] for x in merged["lives"])
lp = Counter(x["platform"] for x in merged["lives"])
lines.append("### 2) 라이브 편성표 — 63 유지 (**신규 0** · 제거 0)")
lines.append("")
lines.append("- 07:26 기준 이미 시작한 방송 없음(가장 이른 방송 12/25 10:00 네이버 쇼핑라이브 「겨울 신상 칸쵸호빵」) → **제거 0**.")
lines.append(
    "- **신규 0건**: 네이버 캘린더(`dc:6` 키즈·`dc:2` 푸드, 12/25~2027-01-02) 신규 21건 중 키즈 0건, `dc:2` 푸드 21건은 전부 성인 건기식·영양제·다이어트·커피(뉴트리·뉴트리원·하루틴·헬스헬퍼 맥스컷·비에날몰·닥터린·CJ웰케어·유한양행·덴프스·올프로틴·달바 비거너리·에센티아팩토리 등) → 제외. "
    "카카오 캘린더(12/25~2027-01-02) 신규 70건도 뷰티·패션·여행·테크·리빙·성인 건기식/다이어트·커피 등으로 **0건**: 식품 신규 16건(클렌즈주스·커피·정관장·이너뷰티티·효소·비타민·유산균·단백질쉐이크 등)은 전부 성인 건강식품이고 키즈 신규 0건('마른파이브 성인/키즈 보온내의'는 패션·'양털양말'은 리빙·'위글위글 라운지 로브'는 패션 → 제외)."
)
date_txt = " · ".join("%d/%d %d" % (int(k[5:7]), int(k[8:10]), v) for k, v in sorted(ld.items()))
lines.append(
    "- 날짜별: %s (합계 63, 네이버 %d · 카카오 %d) · 이미지 63/63 · id·url 중복 0 · 시작 지난 방송 0."
    % (date_txt, lp["네이버 쇼핑라이브"], lp["카카오 쇼핑라이브"])
)
lines.append("")

# ---- 3) weekend ----
cw = {x["id"]: x for x in bak["weekend"]}
new_wk = [x for x in merged["weekend"] if x["id"] not in cw]
wkcat = Counter(x["category"] for x in merged["weekend"])
lines.append("### 3) 주말에뭐하지 — 78 → 83 (**제거 0 · 신규 5 · 재확인 77**)")
lines.append("")
lines.append("- **제거 0건**: 12/25 이전 종료된 일정 없음.")
lines.append(
    "- **재확인 77건**(`checked` 2026-12-25 07:26): 공식 페이지 HTTP 200(76건) + `wk-10` web_fetch(1건) 확인 + 근거 추가. "
    "`wk-26`(롯데타운 크리스마스 마켓)은 HTTP 403이라 `checked` 2026-12-17 07:19 유지(합 82건 `2026-12-25 07:26` + 1건 `2026-12-17 07:19`)."
)
lines.append(
    "- **문구 보완**: `wk-10`·`wk-48`의 12/26~27 기온·강수확률 예보 최신화(12/25 예보) · `wk-69` 한강 눈썰매장 미래한강본부 페이지에서 개장일 12/31(목) 연기·운영 2026.12.31~2027.2.14·09:00~17:00 유지 재확인."
)
lines.append("- **신규 5건**(모두 공식 페이지 확인 · 이미지 실물 HTTP 200·로컬 저장):")
for x in new_wk:
    im = x["image"]
    w, h = Image.open(im).size
    kb = os.path.getsize(im) // 1024
    host = urlparse(x["url"]).netloc
    lines.append(
        "  - `%s` **%s** (%s · %s, %s) — `%s` · 이미지 %d×%d (`%s`, %dKB)."
        % (x["id"], x["title"], x["place"], x["period"], esc(x["fee"]), host, w, h, im, kb)
    )
lines.append(
    "- `weekendNote` 전면 갱신(2026-12-25 07:26 · Apple WeatherKit + AirKorea): 오늘 12/25(금) 성탄절 맑음 -10~3도·강수확률 0%(오전 7시 수원 0도·서울 1도·인천 1도, 오후 바람 18~27km/h), "
    "12/26 맑음 -14~-5도, 12/27 눈 -12~0도(강수확률 45~51%), 12/28 눈날림, 12/31 눈날림. 미세먼지 실측(12/25 07:00) 수원 신풍동 PM2.5 49·서울 용산 50 '나쁨', 인천 신흥 30 '보통'. 한강공원 눈썰매장 12/31 개장 연기 안내·주말 꼭 갈 곳·신규 5건 안내 포함."
)
lines.append(
    "- `weekendUpdatedAt` = 2026-12-25T07:26:00+09:00. 구성: 겨울축제 %d · 전시·체험 %d · 팝업 %d · 도서관·박물관 %d · 공원·자연 %d(합 83). "
    "id·url 중복 0 · 신규 5건 이미지 누락 0 · 기존 4건(wk-26·34·36·41)은 직전 회차와 동일하게 image `\"\"` 유지 · "
    "`images/wk-99.jpg`~`wk-103.jpg` 로컬 파일 존재 확인."
    % (wkcat["겨울축제"], wkcat["전시·체험"], wkcat["팝업"], wkcat["도서관·박물관"], wkcat["공원·자연"])
)
lines.append("")

# ---- 4) gonggu ----
sm = d2["summary"]
new_items = [x for x in merged["gonggu"] if x["code"] not in {y["code"] for y in bak["gonggu"]}]
lines.append("### 4) 오늘공구 — 50건 전면 새 수집 (인기순 39 + 식품 인기순 11 · **신규 13 · 제외 13 · 기간연장 3 · 가격 변동 0**)")
lines.append("")
lines.append(
    "- 수집 기준: `https://www.09now.com/?sort=popular` 인기순 목록이 **39위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝나**, "
    "그 목록과 겹치지 않는 식품 인기순 상위 11건을 이어 붙여 50건을 만들었습니다(40~50번은 전체 인기순이 아니라 식품 인기순 순서). "
    "이미 마감된 공구(12/24 마감분)는 넣지 않았고 순서는 인기순 그대로입니다."
)
lines.append(
    "- 제목·순서·마감 표시는 09now 인기순 목록 화면(`data-code`·`data-title`·`data-deadline`·`data-period`·`data-category-name`·`data-poster-url`)에서, "
    "기간·가격·할인율·카테고리는 09now 상세 페이지(`/dp/{코드}`) 값과 대조해 확인했습니다. 09now가 비로그인 화면에서 내려주는 인스타그램 링크는 변조값이라 쓰지 않았습니다."
)
lines.append(
    "- 링크: **인스타그램 프로필 50건**(계정 미확인 09now 폴백 0건 · 게시물 직링크 0건). 인스타그램 프로필 페이지가 비로그인으로 열려 신규 진행자 4곳(`@jjeopdaejang`·`@poopu_zip`·`@iam.hayan`·`@rami_eun.j`)의 계정을 프로필 화면에서 직접 확인했고, 게시물 직링크 대신 진행자 인스타그램 프로필로 연결했습니다."
)
lines.append(
    "- 직전(12/24 07시) 목록 50건과 비교(`gongguDiff`): **신규 13건 · 제외 13건 · 기간연장 3건 · 가격 변동 0건**."
)
ended = sm["removedEndedTitles"]
out50 = sm["removedOutOfTop50Titles"]
lines.append(
    "  - 제외 13건: 12/24 마감 8건(%s) + 인기순 50건 밖 5건(%s)."
    % (" · ".join(esc(t) for t in ended), " · ".join(esc(t) for t in out50))
)
lines.append(
    "  - 신규 13건(순위/코드): " + " · ".join("%d `%s` %s" % (x["rank"], x["code"], esc(x["title"])) for x in new_items) + "."
)
lines.append(
    "  - 기간연장 3건: "
    + " · ".join("%s (%s → %s, %s → %s)" % (esc(e["title"]), e["from"], e["to"], esc(e["periodFrom"]), esc(e["periodTo"])) for e in sm["extended"])
    + "."
)
closing = sm["todayClosingTitles"]
opening = sm["openingSoonTitles"]
lines.append(
    "- 상태: 진행중 %d · 오늘마감 %d(%s) · 오픈예정 %d(%s). code·title·id 중복 0, rank 1~50 연속, `checked` 2026-12-25 07:26 전건."
    % (
        sm["statusDistribution"]["진행중"],
        sm["todayClosingCount"], " · ".join(esc(t) for t in closing),
        sm["openingSoonCount"], " · ".join(esc(t) for t in opening),
    )
)
lines.append(
    "- 이미지 50건 모두 09now 인스타그램 이미지 URL HTTP 200 확인(`image_check.json`: ok %d · bad %d)."
    % (gping["ok"], gping["bad"] if isinstance(gping["bad"], int) else len(gping["bad"]))
)
lines.append("")
lines.append("| 순위 | 코드 | 상품 | 진행자 | 링크 | 기간 | 가격 | 상태 | url |")
lines.append("|---|---|---|---|---|---|---|---|---|")
for x in merged["gonggu"]:
    lm = "프로필" if x["linkType"] == "instagram_profile" else ("게시물" if x["linkType"] == "instagram_post" else "09now")
    host = x["host"] if str(x["host"]).startswith("@") else "@" + str(x["host"])
    lines.append(
        "| %d | `%s` | %s | %s | %s | %s | %s | %s | %s |"
        % (x["rank"], x["code"], esc(x["title"]), esc(host), lm, esc(x["period"]), x["priceText"], x["status"], x["url"])
    )
lines.append("")

# ---- 5) integrity ----
lines.append("### 5) 무결성 · 시각 · 배포")
lines.append("")
lines.append(
    "- 건수: **deals 100 · lives 63 · weekend 83 · gonggu 50**. 각 배열 `id` 중복 0 · deals·lives·weekend `url` 중복 0 · gonggu `code` 중복 0 · 필수 필드 누락 0."
)
lines.append(
    "  - 오늘공구 `url`은 같은 진행자의 여러 공구가 인스타그램 프로필 주소를 공유하는 것이 링크 규칙상 정상입니다(09now 폴백 0건). 게시물 직링크는 이번 회차 0건입니다."
)
lines.append(
    "  - 핫딜 구성: 판매처 오늘의집 95 · 29CM 5(쿠팡 0건) / 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. "
    "상품 이미지 100/100 · `price >= was` 0 · 할인율 산식 불일치 0 · 72시간 경과 잔존 0."
)
lines.append(
    "  - 라이브 구성: 네이버 33 · 카카오 30, 날짜별 12/25 2 · 12/26 2 · 12/27 5 · 12/28 17 · 12/29 22 · 12/30 7 · 12/31 2 · 1/1 3 · 1/2 3. 이미지 63/63 · url 중복 0."
)
lines.append(
    "  - 주말 구성: 겨울축제 29 · 전시·체험 24 · 팝업 17 · 도서관·박물관 9 · 공원·자연 4. 신규 5건(wk-99~103) 이미지 실물 확인 · 기존 4건(wk-26·34·36·41)은 직전 회차와 동일하게 image `\"\"`."
)
lines.append(
    "- **시각 정합성**: 통합 실행 시각은 **2026-12-25 %s (KST)**. 초안의 `weekendUpdatedAt`(07:26)과 `gongguUpdatedAt`·`gongguLinkCheckedAt`(07:26)은 모두 통합 시각 이전의 실제 확인 시각이라 미래가 아닙니다. "
    "`updatedAt`은 관례대로 통합 시각 **`%s`** 으로 기록했습니다. 전 항목 `checked`·`addedAt`·본문 시각 문구에 **미래 시각 0**(통합 스크립트에서 기계 검증)."
    % (MERGE_HM, UPD)
)
lines.append(
    "- `cd subak-hotdeal && python3 build.py` → `index.html` 내장 `EMBEDDED` 갱신(딜 100건 · 확인 %s). 내장 `EMBEDDED`와 `deals.json` **완전 일치(JSON 동등) 확인**." % UPD
)
lines.append(
    "- 유지 45건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 기존 핫딜·라이브 63건·기존 주말 78건(`wk-10`·`wk-48`·`wk-69`는 `weekendNote` 보완)·기타 메타 필드는 백업과 필드 단위 동일."
)
lines.append(
    "- 초안·작업 파일은 `work/20261225-0700/`(merge_1225.py·merge.out·build_draft.py·build_gonggu.py·details.json·lists.json·gonggu_table.md·image_check.json·deals.backup.0700_1225.json·wk/·live/ 등)와 "
    "`work/draft_part1.json`·`work/draft_gonggu.json`(병합 원본)으로 정리했고, `work/*/pages/` 안의 임시 HTML은 배포 대상이 아닙니다(`.gitignore`: `work/*/pages/`). "
    "신규 로컬 이미지 `images/wk-99.jpg`~`images/wk-103.jpg` 함께 커밋합니다."
)
lines.append("- 이 절이 이번 회차 확인 근거의 기록본입니다.")
lines.append("")
lines.append("")

open(f"{D}/sources_section.md", "w", encoding="utf-8").write("\n".join(lines))
print("sources_section.md 생성 · %d줄 · %d자" % (len(lines), len("\n".join(lines))))
