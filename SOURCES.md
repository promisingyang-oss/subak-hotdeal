# 수박 핫딜 수집 근거 (2026-11-29 확인)

`deals.json`의 18개 항목은 모두 아래 페이지를 직접 열어 가격·할인율을 확인한 값입니다.
가격은 확인 시점 기준이며, 쿠폰·카드·멤버십 조건에 따라 결제가가 달라질 수 있습니다.

## 카테고리별 건수
- 먹깨비 6 · 꼬마용품 6 · 꼬마꼬까 6
- 판매처: 쿠팡 8, 오늘의집 5, G마켓 3, 11번가 2

## 항목별 확인 페이지
| id | 판매처 | 확인한 페이지 | 확인 내용 |
|---|---|---|---|
| meokkaebi-01 | 오늘의집 | https://store.ohou.se/goods/4101909 | 41,160원 → 25,900원(37%), "특가" 표기 |
| meokkaebi-02 | 오늘의집 | https://store.ohou.se/goods/3858894 | 27,900원 → 19,390원(30%) |
| meokkaebi-03 | 오늘의집 | https://store.ohou.se/goods/3808163 | 25,700원 → 17,900원(30%) |
| meokkaebi-04 | 11번가 | https://www.11st.co.kr/products/7785550931 | 93,100원, "30일 내 최저가·온라인최저가" |
| meokkaebi-05 | G마켓 | https://item.gmarket.co.kr/Item?goodscode=3324698770 | 24,900원 → 24,370원(2%), 무료배송 |
| meokkaebi-06 | 오늘의집 | https://store.ohou.se/goods/3449050 | 22,200원 → 17,900원(19%) |
| ggomayongpum-01 | 쿠팡 | https://www.coupang.com/vp/products/8475845799 | 105,900원 → 55,930원(47%) |
| ggomayongpum-02 | 쿠팡 | https://www.coupang.com/vp/products/8160878944 | 41,900원 → 29,990원(28%) |
| ggomayongpum-03 | 쿠팡 | https://www.coupang.com/vp/products/8386711447 | 35,400원 → 22,730원(35%, 쿠폰할인) |
| ggomayongpum-04 | 쿠팡 | https://www.coupang.com/vp/products/7857883733 | 24,900원 → 13,300원(46%) |
| ggomayongpum-05 | G마켓 | https://item.gmarket.co.kr/Item?goodscode=1807812382 | 33,940원 → 28,980원(20%) |
| ggomayongpum-06 | 오늘의집 | https://store.ohou.se/goods/4303939 | 89,000원 → 42,900원(51%), KC인증 CB063R10760-6015 |
| ggomaggokka-01 | 쿠팡 | https://www.coupang.com/vp/products/9290723832 | 189,900원 → 41,350원(78%) |
| ggomaggokka-02 | 쿠팡 | https://www.coupang.com/vp/products/9742789044 | 129,000원 → 36,900원(71%) |
| ggomaggokka-03 | 쿠팡 | https://www.coupang.com/vp/products/8529439129 | 129,900원 → 49,900원(61%) |
| ggomaggokka-04 | G마켓 | https://item.gmarket.co.kr/Item?goodscode=4902100469 | 30,000원 → 21,350원(28%, 쿠폰가) |
| ggomaggokka-05 | 쿠팡 | https://www.coupang.com/vp/products/9794053655 | 79,880원 → 29,880원(62%, 할인가) |
| ggomaggokka-06 | 11번가 | https://www.11st.co.kr/products/7419069591 | 5,900원 → 4,720원(20%)부터, 모음전 최저가 |

## 접근이 막힌 판매처 (사실 그대로)
- **토스쇼핑**: `toss.im/shopping`, `toss.im/toss-shopping` 모두 404. 웹 카탈로그가 없고 앱 전용이라 상품 페이지 URL을 확보하지 못했습니다. (핫딜 커뮤니티의 토스 딜은 `toss.im/_m/...` 앱 딥링크 형태)
- **링크프라이스**: `linkprice.com` 이 403으로 응답해 로그인 전에는 "할인율 급상승" 목록을 볼 수 없었습니다.
- **쿠팡**: 상품 목록/상품 페이지는 열렸으나 로그인 없이는 와우회원가·쿠폰가가 최종 반영되지 않습니다. 표시된 할인가는 비회원 기준입니다.
- 참고로 뽐뿌·베이비핫딜 등 핫딜 커뮤니티의 링크는 대부분 제휴 단축링크(`ozip.me`, `link.gmarket.co.kr`)여서, 원 상품 페이지를 찾아 확인한 뒤 그 URL을 기록했습니다.

## 갱신 시 주의
- 쿠팡 가격은 하루에도 여러 번 바뀌고 "쿠폰할인/와우 가입 쿠폰" 조건이 붙는 항목이 있습니다(ggomayongpum-03, ggomaggokka-04 등). 사이트에 "조건에 따라 다를 수 있음" 문구를 넣는 편이 안전합니다.
- G마켓 meokkaebi-05는 할인율 2%로 사실상 정가 판매(무료배송)입니다. "핫딜" 느낌을 살리려면 더 큰 할인 품목으로 교체하는 편이 좋습니다.
