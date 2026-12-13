import json, shutil
from collections import Counter

SRC='deals.json'
shutil.copy(SRC,'work/deals.before.1214_0000.json')
d=json.load(open(SRC,encoding='utf-8'))
TS='2026-12-14 00:07'
OLD='2026-12-13 22:08'

notes={
 # 오늘의집 21 (curl_cffi chrome124 · price.regularPrice/sellingPrice·isSelling/isSoldOut/isBuyable/isFreeDelivery)
 'new-20261130-12':'47,900원(76,000원) 유지·판매중·무료배송',
 'new-20261204-02':'10,900원(15,000원) 유지·판매중·무료배송',
 'new-20261201-10':'23,900원(45,000원) 유지·판매중·무료배송',
 'new-20261129-20':'21,900원(27,900원) 유지·판매중·무료배송',
 'new-20261129-06':'5,200원(6,500원) 유지·판매중·배송비 3,000원(3만원↑ 무료)',
 'new-20261129-05':'108,900원(125,000원) 유지·판매중·무료배송',
 'new-20261129-02':'41,800원(79,800원) 유지·판매중·무료배송',
 'ohou-new-13':'13,000원(16,200원) 유지·판매중·무료배송',
 'ohou-new-12':'11,900원(16,500원) 유지·판매중·배송 3,500원 선결제',
 'ohou-new-07':'33,900원(79,200원) 유지·판매중·무료배송',
 'ohou-new-05':'63,000원(98,000원) 유지·판매중·무료배송',
 'ohou-new-04':'36,700원(77,960원) 유지·판매중·무료배송',
 'ohou-new-03':'24,900원(37,800원) 유지·판매중·무료배송',
 'ohou-new-02':'16,900원(34,000원) 유지·판매중·무료배송',
 'ohou-new-01':'123,440원(174,000원) 유지·판매중·무료배송',
 'meokkaebi-02':'19,390원(27,900원) 유지·판매중·무료배송',
 'meokkaebi-01':'25,900원(41,160원) 유지·판매중·무료배송',
 'new-20261201-09':'16,490원(32,900원) 유지·판매중·무료배송',
 'new-20261205-01':'8,900원(28,800원) 유지·판매중·무료배송',
 'new-20261205-02':'16,400원(34,900원) 유지·판매중·무료배송',
 'new-20261205-03':'11,490원(29,900원) 유지·판매중·무료배송',
 # G마켓 4 (브라우저로 상품 페이지 직접 열기)
 'new-20261201-19':'G마켓 24,510원 쿠폰가(5%, 25,800원) 유지·무료배송(CJ)',
 'new-20261201-20':'G마켓 14,080원(20%, 17,600원) 유지·배송비 3,000원(3만원↑ 무료)·12/15(화) 출발 예정',
 'gmarket-new-01':'G마켓 16,630원(40%, 28,180원) 유지·배송비 3,000원(10만원↑ 무료)·오늘출발',
 'new-20261201-01':'G마켓 17,900원(14%, 20,900원) 유지·무료배송(롯데택배)·오늘출발',
 # 무신사 3 (curl_cffi safari184 · finalPrice/normalPrice/availability)
 'new-20261210-1':'무신사 최종 28,320원(정가 59,000원) 유지·재고 있음',
 'new-20261207-03':'무신사 최종 8,420원(정가 29,900원) 유지·재고 있음',
 'new-20261203-05':'무신사 최종 35,700원(정가 79,000원) 유지·InStock',
 # 29CM 1 (브라우저 직접 열기)
 'cm29-10':'29CM 23,800원 유지·구매 가능·배송비 2,500원(3만원↑ 무료)·3일 이내 발송',
}

hit=0
left=dict(notes)
got=set()
for x in d['deals']:
    if x['checked']==OLD:
        got.add(x['id'])
        if x['id'] in notes:
            x['sourceNote']=x['sourceNote']+' · 12/14 00:07 재확인('+notes[x['id']]+' → 유지)'
            x['checked']=TS
            hit+=1
            left.pop(x['id'])
print('block size:',len(got),'checked updated:',hit)
print('missing notes for block ids:',got-set(notes))
print('notes without id:',set(notes)-got)

# ---- 라이브 보충 ----
new_lives=[
 {"id":"lv-20261214-940","date":"2026-12-14","time":"20:30","platform":"카카오 쇼핑라이브",
  "title":"우유스틱 홀리데이 에디션! 연말 선물&크리스마스 간식","tag":"주문인증+투표 50분 증정",
  "note":"제주 성이시돌 목장 우유스틱 홀리데이 에디션 340g x 2개 / 성이시돌 스낵 모음전 · 혜택가 공개 예정 (12/14 00:07 캘린더 확인)",
  "url":"https://shoppinglive.kakao.com/live/62365",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261124162023_63d031a483694b76bb194886f5c9ad73.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261219-1","date":"2026-12-19","time":"11:30","platform":"카카오 쇼핑라이브",
  "title":"이롬 12월 크리스마스 특집 라이브 최대 ~57% 할인","tag":"라이브 중 스페셜 사은품",
  "note":"이롬 공식스토어 · 국산약콩 무가당두유 190ml 32·64입 / 국산콩 99.9 두유 190ml 32·64입 외 9종(옵션별 맛·수량 선택) · 혜택가 공개 예정 (12/14 00:07 캘린더 확인)",
  "url":"https://shoppinglive.kakao.com/live/61819",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209141247_fb50a26816944e69ac5d95a8a5d67060.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261219-2","date":"2026-12-19","time":"11:30","platform":"카카오 쇼핑라이브",
  "title":"[돈시몬] 착즙주스 명가 오렌지 & 인기주스 LIVE","tag":"구매왕 오렌지 1L 4팩 증정",
  "note":"돈시몬 공식몰 · 100% NFC 착즙주스 2L·1L (토마토/오렌지/적포도/만다린/자몽/사과 등) 전구성 모음전 · 혜택가 공개 예정 (12/14 00:07 캘린더 확인)",
  "url":"https://shoppinglive.kakao.com/live/62876",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209160734_77580e5c7e664156be926290f4428838.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261219-3","date":"2026-12-19","time":"11:30","platform":"카카오 쇼핑라이브",
  "title":"찍어 먹는 믹스밀 야채찜 후무스/과카몰리 골라 받기","tag":"라이브 한정 디올 립글로즈 증정",
  "note":"자연원 · 믹스밀 바로데워먹는 야채찜 1kg x 3팩 + 후무스/과카몰리 증정 · 혜택가 공개 예정 (12/14 00:07 캘린더 확인)",
  "url":"https://shoppinglive.kakao.com/live/62606",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261211144737_ffe535993eee46898c7eabd9a288a7dc.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261220-1","date":"2026-12-20","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[네이버단독] 12/20(일) 해리포터x오설록 선런칭! 최대 40%_1차","tag":"네이버 단독 선런칭 · 최대 40%",
  "note":"[해리포터X오설록] 호그와트 티 베리에이션 기숙사 세트(티 베리에이션 30 + 담요 + 머그 + 텀블러) 122,000원 → 73,200원(40%) · 무료배송 · 2차 방송 19:00 (12/14 00:07 캘린더 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2117945",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMDhfMTMg/MDAxNzk2NzAyMjg5MDUx.gQMETw5Ewj6yQ8UaOjmrUVgNX3wKBUaQLtkYiH4afV8g.qjIOSi320FVqr0KjIEqLaWkVfCso3XCIbfZ61NiRFcYg.JPEG/image.jpg?type=w600_q90"},
 {"id":"lv-20261220-2","date":"2026-12-20","time":"12:00","platform":"네이버 쇼핑라이브",
  "title":"올해 마지막! 브랜드데이! 포켓몬 단독 라이브~! 인기상품 최대혜택!","tag":"구매인증 사은품 · 퀴즈 이벤트",
  "note":"락앤락X포켓몬 피카츄 바로한끼 밥용기 355ml 3P 세트 외 인기상품 · 판매예정 · 배송비 3,000원 (12/14 00:07 캘린더 확인)",
  "url":"https://shoppinglive.naver.com/livebridge/2111333",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMDdfNjMg/MDAxNzk2NjEwNjM3MzA1._FzAaVihPkUU1YVzCPNzpQDtJOCYiXogpxfYdpkL1dcg.W7scxaoGHZLnH3ITVohoTnRDLgvhxmrtt0qjorBSjPUg.PNG/image.png?type=w600_q90"},
]
have={l['id'] for l in d['lives']}
key={(l['date'],l['time'],l['title']) for l in d['lives']}
added=0
for nl in new_lives:
    if nl['id'] in have or (nl['date'],nl['time'],nl['title']) in key:
        print('skip dup',nl['id']); continue
    d['lives'].append(nl); added+=1
d['lives'].sort(key=lambda l:(l['date'],l['time'],l['platform']))
print('lives added:',added,'total',len(d['lives']))

d['updatedAt']='2026-12-14T00:07:00+09:00'
json.dump(d,open(SRC,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('deals',len(d['deals']),'lives',len(d['lives']),'weekend',len(d['weekend']),'gonggu',len(d['gonggu']))
print(Counter(x.get('checked') for x in d['deals']))
print(Counter(x['date'] for x in d['lives']))
print(Counter(x['source'] for x in d['deals']))
