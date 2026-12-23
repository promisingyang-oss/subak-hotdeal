#!/usr/bin/env python3
"""2026-12-24 07시 SOURCES.md 절 생성 — deals.json(병합 후) + 초안에서 값을 읽어 만든다."""
import json
import datetime
import os
from collections import Counter
from urllib.parse import urlparse
from PIL import Image

D = "work/20261224-0700"
merged = json.load(open("deals.json", encoding="utf-8"))
d1 = json.load(open("work/draft_part1.json", encoding="utf-8"))
d2 = json.load(open("work/draft_gonggu.json", encoding="utf-8"))
bak = json.load(open(f"{D}/deals.backup.0700_1224.json", encoding="utf-8"))
gping = json.load(open(f"{D}/image_check.json", encoding="utf-8"))

UPD = merged["updatedAt"]
MERGE_HM = UPD[11:16]

def esc(s):
    return str(s).replace("|", "\\|")

# ---- header ----
lines = []
lines.append(
    "## 2026-12-24 07:00 네 탭 전체 갱신 — 핫딜 100 유지(51건 확인 · 교체 0 · 가격 변동 0 · 쿠팡 403 중단) · "
    "라이브 64 → 65(신규 1: 12/24 11:00 네이버 「[블루밍] 네추럴라이즈 브랜드데이」) · "
    "주말 67 → 78(제거 0 · 신규 11: wk-88~98 · 재확인 66 · **한강 눈썰매장 12/31 연기 정정**) · "
    "**오늘공구 50건 새 수집**(인기순 39 + 식품 인기순 11, 신규 11 · 제외 11 · 기간연장 0 · 가격 변동 0 · 오늘마감 8 · 오픈예정 4 · 인스타 프로필 50 · 09now 0) "
    "(핫딜 100 · 라이브 65 · 주말 78 · 오늘공구 50) (`updatedAt` %s)" % UPD
)
lines.append("")
lines.append(
    "07:00 전체 갱신 회차입니다. 초안 `work/draft_part1.json`(핫딜·라이브·주말)과 `work/draft_gonggu.json`(오늘공구)을 "
    "`work/20261224-0700/merge_1224.py`로 통합해 `deals.json`에 반영했습니다. 직전 배포본 백업 "
    "`work/20261224-0700/deals.backup.0700_1224.json`(통합 전 `deals.json`과 동일). "
    "초안의 라이브 신규 1건이 배열 끝에 붙어 있어 날짜·시각 오름차순으로 정렬(동시각 상대 순서 유지)했습니다."
)
lines.append("")

# ---- 1) deals ----
lines.append("### 1) 핫딜 — 100건 유지 (**교체 0 · 가격 변동 0 · 품절 0**), 오늘의집 94 · 29CM 5 · G마켓 1 = 51건 확인 / 쿠팡은 403으로 중단")
lines.append("")
lines.append(
    "- **순환 구간 2개 = 51건 확인**: `checked` 가장 오래된 두 구간 `2026-12-23 21:12` 25건(오늘의집 20 · 29CM 5)과 "
    "`2026-12-23 22:11` 26건(오늘의집 26)을 실제 상품 페이지로 확인 → 가격 변동·품절 0, 교체 0 → `checked` **2026-12-24 07:17**로 갱신(51건)."
)
lines.append(
    "  - 오늘의집 46건 — `curl_cffi chrome124`로 `store.ohou.se/goods/{id}` 상품 페이지 HTTP 200 · "
    "`sellingPrice`·`regularPrice`·`isSoldOut=false`·`isBuyable=true`·`goodsStatus: \"ON_SALE\"`·`isSelling: true` 전건 일치 확인 → 유지."
)
lines.append("  - 29CM 5건 — `curl_cffi chrome110` 상품 페이지 200, 화면 표시가·정가 일치, 품절 표기 없음 → 유지.")
lines.append(
    "- **쿠팡 — 대표 1건 시험 후 차단 지속으로 중단**: `https://www.coupang.com/vp/products/6904721397`을 "
    "curl_cffi chrome124·chrome110으로 열어 **403 Access Denied** → 추가 시도 없이 중단. **쿠팡 항목 현재 0건**."
)
lines.append(
    "- **72시간 경과 0건**(`addedAt` 기준): 가장 오래된 `new-20261221-1`(2026-12-21 09:14 등록)이 70.1시간 경과로 72시간 미만 — "
    "오늘 09:14경 도래 예정이라 다음 회차 교체 확인 대상. 교체 0건."
)
chk = Counter(x["checked"] for x in merged["deals"])
lines.append(
    "- `checked` 분포: **12-24 07:17 = %d** / 12-23 23:13 = %d / 12-24 00:09 = %d (합 100) · 미래 시각 0 · id·url·상품명 중복 0 · 이미지 100/100 · `price >= was` 0 · 할인율 산식 불일치 0."
    % (chk["2026-12-24 07:17"], chk["2026-12-23 23:13"], chk["2026-12-24 00:09"])
)
src = Counter(x["source"] for x in merged["deals"])
cat = Counter(x["cat"] for x in merged["deals"])
lines.append(
    "- 구성: 판매처 오늘의집 %d · 29CM %d · G마켓 %d(쿠팡 0건) / 카테고리 키즈 %d · 유아용품 %d · 기저귀·물티슈 %d · 간식 %d · 음료·유제품 %d · 과일·채소 %d · 분유·이유식 %d · 냉동·간편식 %d."
    % (src["오늘의집"], src["29CM"], src["G마켓"], cat["키즈"], cat["유아용품"], cat["기저귀·물티슈"], cat["간식"], cat["음료·유제품"], cat["과일·채소"], cat["분유·이유식"], cat["냉동·간편식"])
)
lines.append("")

# ---- 2) lives ----
ld = Counter(x["date"] for x in merged["lives"])
lp = Counter(x["platform"] for x in merged["lives"])
lines.append("### 2) 라이브 편성표 — 64 → 65 (**신규 1** · 제거 0)")
lines.append("")
lines.append("- 07:17 기준 이미 시작한 방송 없음(가장 이른 방송 12/24 08:30 카카오 쇼핑라이브 「메리위칙! WITH 잇섭」) → **제거 0**.")
lines.append(
    "- **신규 1건 추가**: `lv-20261224-2094047` **[블루밍] 네추럴라이즈 브랜드데이 UP TO 75% 역대급 특가** — 12/24 11:00, 네이버 쇼핑라이브 "
    "(`https://shoppinglive.naver.com/livebridge/2094047`), 키즈 겨울왕국 자일리톨 아이스 스톤 19,900원·키즈 꾸미 젤리 990원부터·키즈 종합 영양제 꾸미 혼합 3종 38,900원 등 상품 19종, 이미지 `g-selected.pstatic.net` og:image HTTP 200."
)
lines.append(
    "- **제외**: 네이버 캘린더 `dc:2` 푸드 신규 16건은 전부 성인 건기식·다이어트·커피(덴프스·헬스헬퍼 맥스컷·비에날씬·뉴트리 에버콜라겐·하루틴·CJ웰케어·유한양행·닥터프로그램 마더스케어·달바 비거너리·에센티아팩토리 등) → 0건. "
    "카카오 캘린더(12/24~12/31) 신규 56건도 뷰티·패션·여행·테크·리빙·성인 건기식/다이어트·커피 등으로 **0건**('Thinkway 토체프101'은 기계식 키보드, '마른파이브 성인/키즈 보온내의'는 성인 보온내의로 제외)."
)
date_txt = " · ".join("%d/%d %d" % (int(k[5:7]), int(k[8:10]), v) for k, v in sorted(ld.items()))
lines.append(
    "- 날짜별: %s (합계 65, 네이버 %d · 카카오 %d) · 이미지 65/65 · id·url 중복 0 · 시작 지난 방송 0."
    % (date_txt, lp["네이버 쇼핑라이브"], lp["카카오 쇼핑라이브"])
)
lines.append("")

# ---- 3) weekend ----
cw = {x["id"]: x for x in bak["weekend"]}
new_wk = [x for x in merged["weekend"] if x["id"] not in cw]
wkcat = Counter(x["category"] for x in merged["weekend"])
wchk = Counter(x["checked"] for x in merged["weekend"])
lines.append("### 3) 주말에뭐하지 — 67 → 78 (**제거 0 · 신규 11 · 재확인 66**)")
lines.append("")
lines.append("- **제거 0건**: 12/23(수) 이전 종료된 당일성 일정 없음.")
lines.append(
    "- **재확인 66건**(`checked` 2026-12-24 07:17): 공식 페이지 HTTP 200(65건) + wk-10 web_fetch(1건) 확인 + 근거 추가. "
    "`wk-26`(롯데타운 크리스마스 마켓)은 HTTP 403이라 `checked` 2026-12-17 07:19 유지(합 77건 `2026-12-24 07:17` + 1건 `2026-12-17 07:19`)."
)
lines.append(
    "- **중요 정정 — `wk-69` 한강 눈썰매장(뚝섬·여의도)**: 서울시 미래한강본부 공식 페이지에서 평년보다 높은 기온으로 인공눈 생성이 어려워 개장일을 12/24(목)→**12/31(목)**로 연기함을 확인. "
    "운영기간을 **2026.12.31~2027.2.14(09:00~17:00)**로 정정(잠원 한강공원 눈썰매장은 수영장 리모델링 공사로 미운영 유지)."
)
lines.append(
    "- **문구 보완**: `wk-18` 국립과천과학관 겨울방학 프로그램(크리스마스 Sci-POP 2.0 12.15~27·곤충생태관 이벤트 12.19~27·중력연구소 12.25~2027.2.5 무료·소원 타임캡슐 12.5~27 등) 근거 추가 · "
    "`wk-10`·`wk-48`의 12/26~27 기온·강수확률 예보 최신화."
)
lines.append("- **신규 11건**(모두 공식 페이지 확인 · 이미지 실물 HTTP 200·로컬 저장):")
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
    "- `weekendNote` 전면 갱신(2026-12-24 07:17 · Apple WeatherKit + AirKorea): 오늘 12/24(목) 수원·서울·인천 대체로 흐림 -1~6도(서울 0~5·인천 -1~6), 강수확률 0%, "
    "12/25 성탄절 맑음 -10~2도(바람 18~25km/h), 12/26 맑음 -13~-7도(서울 -13~-7·인천 -11~-5), 12/27 눈 -12~-1도(서울 -12~-1·인천 -12~0, 강수확률 43~53%), 12/28 눈날림. "
    "초미세먼지 실측 서울 용산 47·인천 신흥 59 '나쁨', 수원 신풍동 31 '보통'. 주말 꼭 갈 곳·연말 일정·신규/정리 안내 포함."
)
lines.append(
    "- `weekendUpdatedAt` = 2026-12-24T07:17:00+09:00. 구성: 겨울축제 %d · 전시·체험 %d · 팝업 %d · 도서관·박물관 %d · 공원·자연 %d(합 78). "
    "id·url 중복 0 · 신규 11건 이미지 누락 0 · 기존 4건(wk-26·34·36·41)은 직전 회차와 동일하게 image `\"\"` 유지 · "
    "`images/wk-88.jpg`~`wk-98.jpg` 로컬 파일 존재 확인."
    % (wkcat["겨울축제"], wkcat["전시·체험"], wkcat["팝업"], wkcat["도서관·박물관"], wkcat["공원·자연"])
)
lines.append("")

# ---- 4) gonggu ----
sm = d2["summary"]
gd = d2["gongguDiff"]
new_items = [x for x in merged["gonggu"] if x["code"] not in {y["code"] for y in bak["gonggu"]}]
lines.append("### 4) 오늘공구 — 50건 전면 새 수집 (인기순 39 + 식품 인기순 11 · **신규 11 · 제외 11 · 기간연장 0 · 가격 변동 0**)")
lines.append("")
lines.append(
    "- 수집 기준: `https://www.09now.com/?sort=popular` 인기순 목록이 **39위에서 \"더 많은 공구는 휴대폰 앱에서 확인하세요\"로 끝나**, "
    "그 목록과 겹치지 않는 식품 인기순 상위 11건을 이어 붙여 50건을 만들었습니다(40~50번은 전체 인기순이 아니라 식품 인기순 순서). "
    "이미 마감된 공구(12/23 마감분)는 넣지 않았고 순서는 인기순 그대로입니다."
)
lines.append(
    "- 제목·순서·마감 표시는 09now 인기순 목록 화면(`data-code`·`data-title`·`data-deadline`·`data-period`·`data-category-name`·`data-poster-url`)에서, "
    "기간·가격·할인율·카테고리는 09now 상세 페이지(`/dp/{코드}`) 값과 대조해 확인했습니다. 09now가 비로그인 화면에서 내려주는 인스타그램 링크는 변조값이라 쓰지 않았습니다."
)
lines.append(
    "- 링크: **인스타그램 프로필 50건**(계정 미확인 09now 폴백 0건 · 게시물 직링크 0건). 인스타그램이 비로그인 접속을 로그인으로 막아 이번 수집에서도 공구 오픈 게시물(`/p/`, `/reel/`) 주소를 직접 확인하지 못했고, 계정이 확인된 진행자는 프로필로 연결했습니다."
)
lines.append(
    "- 직전(12/23 07시) 목록 50건과 비교(`gongguDiff`): **신규 11건 · 제외 11건 · 기간연장 0건 · 가격 변동 0건**."
)
ended = sm["removedEndedTitles"]
out50 = sm["removedOutOfTop50Titles"]
lines.append(
    "  - 제외 11건: 12/23 마감 8건(%s) + 인기순 50건 밖 3건(%s)."
    % (" · ".join(esc(t) for t in ended), " · ".join(esc(t) for t in out50))
)
lines.append(
    "  - 신규 11건(순위/코드): " + " · ".join("%d `%s` %s" % (x["rank"], x["code"], esc(x["title"])) for x in new_items) + "."
)
closing = sm["todayClosingTitles"]
opening = sm["openingSoonTitles"]
lines.append(
    "- 상태: 진행중 %d · 오늘마감 %d(%s) · 오픈예정 %d(%s). code·title·id 중복 0, rank 1~50 연속, `checked` 2026-12-24 07:30 전건."
    % (
        sm["statusDistribution"]["진행중"],
        sm["todayClosingCount"], " · ".join(esc(t) for t in closing),
        sm["openingSoonCount"], " · ".join(esc(t) for t in opening),
    )
)
lines.append(
    "- 이미지 50건 모두 09now 인스타그램 이미지 URL HTTP 200 확인(`image_check.json`: ok %d · bad %d)."
    % (gping["ok"], len(gping["bad"]))
)
lines.append("")
lines.append("| 순위 | 코드 | 상품 | 진행자 | 링크 | 기간 | 가격 | 상태 | url |")
lines.append("|---|---|---|---|---|---|---|---|---|")
for x in merged["gonggu"]:
    lm = "프로필" if x["linkType"] == "instagram_profile" else ("게시물" if x["linkType"] == "instagram_post" else "09now")
    lines.append(
        "| %d | `%s` | %s | @%s | %s | %s | %s | %s | %s |"
        % (x["rank"], x["code"], esc(x["title"]), esc(x["host"]), lm, esc(x["period"]), x["priceText"], x["status"], x["url"])
    )
lines.append("")

# ---- 5) integrity ----
lines.append("### 5) 무결성 · 시각 · 배포")
lines.append("")
lines.append(
    "- 건수: **deals 100 · lives 65 · weekend 78 · gonggu 50**. 각 배열 `id` 중복 0 · deals·lives·weekend `url` 중복 0 · gonggu `code` 중복 0 · 필수 필드 누락 0."
)
lines.append(
    "  - 오늘공구 `url`은 같은 진행자의 여러 공구가 인스타그램 프로필 주소를 공유하는 것이 링크 규칙상 정상입니다(09now 폴백 0건). 게시물 직링크는 이번 회차 0건입니다."
)
lines.append(
    "  - 핫딜 구성: 판매처 오늘의집 94 · 29CM 5 · G마켓 1(쿠팡 0건) / 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. "
    "상품 이미지 100/100 · `price >= was` 0 · 할인율 산식 불일치 0 · 72시간 경과 0."
)
lines.append(
    "  - 라이브 구성: 네이버 34 · 카카오 31, 날짜별 12/24 23 · 12/25 2 · 12/26 2 · 12/27 4 · 12/28 13 · 12/29 15 · 12/30 5 · 12/31 1. 이미지 65/65 · url 중복 0."
)
lines.append(
    "  - 주말 구성: 겨울축제 27 · 전시·체험 23 · 팝업 17 · 도서관·박물관 7 · 공원·자연 4. 신규 11건(wk-88~98) 이미지 실물 확인 · 기존 4건(wk-26·34·36·41)은 직전 회차와 동일하게 image `\"\"`."
)
lines.append(
    "- **시각 정합성**: 통합 실행 시각은 **2026-12-24 %s (KST)**. 초안의 `weekendUpdatedAt`(07:17)과 `gongguUpdatedAt`·`gongguLinkCheckedAt`(07:30)은 모두 통합 시각 이전의 실제 확인 시각이라 미래가 아닙니다. "
    "`updatedAt`은 관례대로 통합 시각 **`%s`** 으로 기록했습니다. 전 항목 `checked`·`addedAt`·본문 시각 문구에 **미래 시각 0**(통합 스크립트에서 기계 검증)."
    % (MERGE_HM, UPD)
)
lines.append(
    "- `cd subak-hotdeal && python3 build.py` → `index.html` 내장 `EMBEDDED` 갱신(딜 100건 · 확인 %s). 내장 `EMBEDDED`와 `deals.json` **완전 일치(JSON 동등) 확인**." % UPD
)
lines.append(
    "- 초안·작업 파일은 `work/20261224-0700/`(merge_1224.py·merge.out·build_draft.py·build_gonggu.py·details.json·lists.json·gonggu_table.md·image_check.json·deals.backup.0700_1224.json·wk/·live/ 등)와 "
    "`work/draft_part1.json`·`work/draft_gonggu.json`(병합 원본)으로 정리했고, `work/*/pages/` 안의 임시 HTML은 배포 대상이 아닙니다(`.gitignore`: `work/*/pages/`). "
    "신규 로컬 이미지 `images/wk-88.jpg`~`images/wk-98.jpg` 함께 커밋합니다."
)
lines.append("- 이 절이 이번 회차 확인 근거의 기록본입니다.")
lines.append("")
lines.append("")

open(f"{D}/sources_section.md", "w", encoding="utf-8").write("\n".join(lines))
print("sources_section.md 생성 · %d줄 · %d자" % (len(lines), len("\n".join(lines))))
