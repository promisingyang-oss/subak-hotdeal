# -*- coding: utf-8 -*-
import json, collections
d=json.load(open('/workspace/subak-hotdeal/deals.json'))
b=json.load(open('/workspace/subak-hotdeal/work/20261226-1000/deals.backup.1000_1226.json'))
T=json.load(open('/workspace/subak-hotdeal/work/20261226-1000/targets.json'))
tset=set(T)
oh=json.load(open('/workspace/subak-hotdeal/work/20261226-1000/verify_ohou.json'))
v29=json.load(open('/workspace/subak-hotdeal/work/20261226-1000/verify29full.json'))
sel=[x for x in d['deals'] if x['id'] in tset]

def won(n): return format(int(n),',')

lines=[]
lines.append('## 2026-12-26 10:04 10시 회차 — 순환 점검 26건 확인(26건 전원 유지 · 가격 변동·품절·판매중지 0; 오늘의집 21 · 29CM 5) · 72시간 도래 0(다음 12/26 11:20 36건·11:24 37건) · 라이브 62(지난 방송 1건 제거 · 신규 0) · 쿠팡 403 유지 (`updatedAt` 2026-12-26T10:04:00+09:00)')
lines.append('')
lines.append('10시 정기 순환 회차입니다. `weekend`(87건)·`gonggu`(50건)와 `note`·`weekendNote`·`weekendUpdatedAt`·`gongguNote`·`gongguUpdatedAt`·`gongguLinkCheckedAt`은 그대로 보존했고(백업 `work/20261226-1000/deals.backup.1000_1226.json`과 필드 단위 동일 확인), `deals`는 100건을 유지했습니다(26건 대상 · 유지 26 · 교체 0). 작업 파일은 `work/20261226-1000/`(`targets.json` · `verify_ohou.py`·`.json`·`.log` · `verify29.py`·`verify_29_full.py`·`.log`·`verify29full.json` · `pages/` · `coupang_probe.py`·`.log` · `apply_1000.py`·`.out` · `apply_meta.json` · `live/` 수집·diff 산출물 · `sources_section.md`).')
lines.append('')
lines.append('### 1) 순환 점검 26건 — `checked` 2026-12-26 07:14 구간 53건 중 앞 절반 26건')
lines.append('')
lines.append('- 대상: `checked`가 가장 오래된 **2026-12-26 07:14 구간 53건 중 앞 절반 26건** — 오늘의집 21 · 29CM 5. 키즈 20 · 음료·유제품 4 · 유아용품 2. (같은 구간의 나머지 27건은 11시 회차 몫으로 유지.)')
lines.append('- **오늘의집 21건** (`curl_cffi` chrome124, `store.ohou.se/goods/{id}` 21/21 HTTP 200): 21건 모두 카드값(`sellingPrice`·`regularPrice` 일치, 할인율 반올림 오차 1%p 이내), `isSoldOut:false`·`isBuyable:true`·`isSelling:true`·`goodsStatus:"ON_SALE"`·HTML `품절` 문구 0건 → 가격 변동·품절·판매중지 없음.')
lines.append('- **29CM 5건** (`curl_cffi` chrome110, `www.29cm.co.kr/products/{id}` 5/5 HTTP 200): 화면 표시가(`pdp_product_price`)·정가 취소선 모두 카드값과 일치, 가용성 `InStock`·`ON_STOCK` 옵션 3~21개·`SOLD_OUT` 0·`품절` 문구 없음 → 가격 변동·품절·판매중지 없음.')
for cat in ['키즈','음료·유제품','유아용품']:
    xs=[x for x in sel if x['cat']==cat]
    ohs=[x for x in xs if x['source']=='오늘의집']; c29=[x for x in xs if x['source']=='29CM']
    parts=[]
    for x in ohs:
        v=oh[x['id']]; gid=x['url'].split('/goods/')[1]
        parts.append('`%s` %s (`%s`) — %s원(%s원·%s%%, 리뷰 %s)' % (x['id'], x['name'], gid, won(x['price']), won(x['was']), x['disc'], v['rev']))
    s='  - %s %d — 오늘의집 %d' % (cat, len(xs), len(ohs))
    if ohs: s += ': ' + ' · '.join(parts)
    if c29:
        parts2=[]
        for x in c29:
            pid=x['url'].rsplit('/',1)[-1]; dv=v29[pid]
            rv = ('리뷰 %s(%s)' % (dv['reviews'], dv.get('rating'))) if dv.get('reviews') else '리뷰 없음'
            parts2.append('`%s` %s (`%s`) — %s원(%s원·%s%%, %s)' % (x['id'], x['name'], pid, won(x['price']), won(x['was']), x['disc'], rv))
        s += (' · ' if ohs else ' ') + '29CM %d: ' % len(c29) + ' · '.join(parts2)
    lines.append(s)
lines.append('- **가격 인하 0 · 가격 인상 0 · 품절 0 · 판매중지 0 · 종료 0.** 26건은 `sourceNote`에 `12/26 10:04 재확인(…) → 유지`를 덧붙이고 `checked`를 2026-12-26 10:04로 갱신했습니다. `checked` 분포: 12/26 07:14 27 · 08:04 19 · 09:04 28 · 10:04 26.')
lines.append('')
lines.append('### 2) 72시간 규칙 — 도래 0건')
lines.append('')
lines.append('- 처리 시각 2026-12-26 10:04 기준 `addedAt` 72시간 경과 상품은 **0건**입니다. 가장 이른 `addedAt`은 `new-20261223-a1` 등 36건의 2026-12-23T11:20(도래 12/26 11:20), `new-20261223-b1` 등 37건의 2026-12-23T11:24(도래 12/26 11:24)입니다.')
lines.append('- 다음 도래(24시간 내 89건): **12/26 11:20** 36건 · **11:24** 37건 · 12:12 3건 · 14:11 1건 · 16:08 1건 · 19:09 1건 · 12/27 09:15 1건 · 10:13 3건 · 11:16 1건 · 12:15 2건 · 13:19 4건 · 18:10 1건 · 19:11 2건 · 12/28 07:26 2건 · 15:16 1건 · 21:18 2건 · 22:15 2건 — 다음 11시 회차에서 11:20·11:24 대량 73건 교체가 필요합니다.')
lines.append('- 후보 수집·교체 없음(`deals` 100건 유지, id·url·상품명 중복 0).')
lines.append('')
lines.append('### 3) 쿠팡 차단 시험')
lines.append('')
lines.append('- 대표 1건 `curl_cffi`(chrome124·chrome110) `https://www.coupang.com/vp/products/6904721397` → **403**(397·399바이트, `Access Denied`) → 차단 지속으로 **즉시 중단**(목록 쿠팡 0건 유지).')
lines.append('')
lines.append('### 4) 라이브 편성표 — 62 (지난 방송 1건 제거 · 신규 0)')
lines.append('')
lines.append('- **지난 방송 제거 1건**: 10:04 기준 시작 시각이 지난 등록 방송 `lv-20261226-62709`(카카오 쇼핑라이브 · 12/26 10:00 · 신세계푸드 라이브) 제거. 가장 이른 남은 방송은 12/26 11:30 카카오(돈시몬 X 티니핑).')
lines.append('- **수집**: 네이버 쇼핑라이브 캘린더(12/26~2027-01-03, `dc:6` 키즈·`dc:2` 푸드)와 카카오 쇼핑라이브 캘린더(같은 기간, 식품·키즈·ALL 탭)를 수집해 `lives`와 대조했습니다.')
lines.append('- **신규 보충 0건**: 미등록 후보는 네이버 22건·카카오 76건으로 **09:04 회차의 미등록 후보 집합과 완전히 동일**합니다(diff 결과 동일, 신규 등장 0). 미등록 후보는 뷰티·패션·테크·여행·성인 건강식품·커피·이너뷰티 중심으로 육아·키즈·식료품 기준에 해당하지 않습니다.')
lines.append('- 결과: **62건**(네이버 31 · 카카오 31), 날짜별 12/26 1 · 12/27 5 · 12/28 17 · 12/29 22 · 12/30 7 · 12/31 2 · 1/1 3 · 1/2 3 · 1/3 2. id·url 중복 0, 이미지 누락 0, 시작 지난 방송 0, 날짜·시각 오름차순 유지. 제거한 1건 외 62건은 백업과 동일. 네이버 타임라인에 안 뜨는 기존 등록 4건(`2125593`·`2141025`·`2103303`·`2138598`)은 12/28~12/30 방송 예정으로 변동 없이 유지.')
lines.append('')
lines.append('### 5) 결과 · 검증')
lines.append('')
lines.append('- `deals` 100건(오늘의집 95 · 29CM 5 · 쿠팡 0), 카테고리 키즈 26 · 유아용품 14 · 기저귀·물티슈 14 · 간식 12 · 음료·유제품 11 · 과일·채소 8 · 분유·이유식 8 · 냉동·간편식 7. id·url·상품명 중복 0, 이미지 누락 0, `price >= was` 0, 할인율 오차 1%p 이내, 72시간 경과 잔존 0.')
lines.append('- 대상 26건은 `checked`·`sourceNote` 외 필드는 백업과 완전 동일, 나머지 74건·`lives`(제거 1건 외)·`weekend`·`gonggu`·기타 메타 필드는 백업과 필드 단위 동일.')
lines.append('- `python3 build.py` → `index.html` 내장 `EMBEDDED`가 `deals.json`과 JSON 동등(딜 100 · 라이브 62 · 주말 87 · 오늘공구 50 · `updatedAt` 2026-12-26T10:04:00+09:00).')
lines.append('- 이 절이 이번 회차 확인 근거의 기록본입니다.')
lines.append('')
open('/workspace/subak-hotdeal/work/20261226-1000/sources_section.md','w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('\n'.join(lines)[:4000])
