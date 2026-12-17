import json, os, shutil
from datetime import datetime, timedelta, timezone
KST=timezone(timedelta(hours=9))
now=datetime.now(KST)
stamp=now.strftime('%Y-%m-%d %H:%M')
short=now.strftime('%m/%d %H:%M')
base=os.path.join(os.path.dirname(__file__),'..','..')
p=os.path.join(base,'deals.json')
shutil.copy(p, os.path.join(os.path.dirname(__file__),'deals.backup.2105_1217.json'))
d=json.load(open(p,encoding='utf-8'))

# 1) 25건 재확인 (오늘의집 24 + G마켓 1)
notes={
 'https://store.ohou.se/goods/1725553':'오늘의집 14,900원·정가 30,900원(51%) 유지·재고 있음(isSoldOut false)·평점 리뷰 205·무료배송',
 'https://store.ohou.se/goods/2157677':'오늘의집 9,900원·정가 15,900원(37%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/2157674':'오늘의집 9,900원·정가 15,900원(37%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/3217302':'오늘의집 20,160원·정가 25,200원(20%) 유지·재고 있음·무료배송·내일 출발',
 'https://store.ohou.se/goods/3217303':'오늘의집 18,720원·정가 23,400원(20%) 유지·재고 있음·무료배송·내일 출발',
 'https://store.ohou.se/goods/4175128':'오늘의집 11,900원·정가 15,900원(25%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/2918791':'오늘의집 29,900원·정가 38,900원(23%) 유지·재고 있음·무료배송·리뷰 36',
 'https://store.ohou.se/goods/3244076':'오늘의집 33,900원·정가 88,000원(61%) 유지·재고 있음·무료배송·내일 출발',
 'https://store.ohou.se/goods/4065067':'오늘의집 49,900원·정가 89,760원(44%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/4320404':'오늘의집 17,900원·정가 31,200원(42%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/3755239':'오늘의집 20,800원·정가 36,000원(42%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/3893813':'오늘의집 16,700원·정가 24,000원(30%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/2469709':'오늘의집 23,600원·정가 32,000원(26%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/3790756':'오늘의집 24,100원·정가 29,900원(19%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/3860866':'오늘의집 17,600원·정가 24,900원(29%) 유지·재고 있음·무료배송·리뷰 97',
 'https://store.ohou.se/goods/1665880':'오늘의집 20,600원·정가 24,000원(14%) 유지·재고 있음·무료배송·리뷰 59',
 'https://store.ohou.se/goods/2469725':'오늘의집 10,900원·정가 13,000원(16%) 유지·재고 있음·무료배송·내일 출발',
 'https://store.ohou.se/goods/3389349':'오늘의집 18,500원·정가 22,900원(19%) 유지·재고 있음·무료배송·리뷰 11',
 'https://store.ohou.se/goods/1594423':'오늘의집 13,900원·정가 32,900원(57%) 유지·재고 있음·무료배송·리뷰 4,736·과일 구매 1위',
 'https://store.ohou.se/goods/2506949':'오늘의집 23,900원·정가 65,900원(63%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/3264399':'오늘의집 16,370원·정가 32,740원(50%) 유지·재고 있음·무료배송·내일 출발',
 'https://store.ohou.se/goods/4013225':'오늘의집 18,800원·정가 36,900원(49%) 유지·재고 있음·무료배송',
 'https://item.gmarket.co.kr/Item?goodscode=4885480024':'G마켓 20,400원 쿠폰가·기존가 27,900원(26%) 유지·무료배송(CJ)·12/21(월) 출발·12/22 도착 99%',
 'https://store.ohou.se/goods/4146380':'오늘의집 9,900원·정가 15,900원(37%) 유지·재고 있음·무료배송',
 'https://store.ohou.se/goods/4041718':'오늘의집 67,500원·정가 89,700원(24%) 유지·재고 있음·무료배송·68P 적립',
}
upd=0; miss=[]
for x in d['deals']:
    if x.get('checked')!='2026-12-17 17:12': continue
    u=x['url']
    if u not in notes: miss.append(u); continue
    x['sourceNote']=x['sourceNote'].rstrip()+' · '+short+' 재확인('+notes[u]+') → 유지'
    x['checked']=stamp
    upd+=1
print('updated deals',upd,'missing',miss)

# 2) 라이브: 이미 시작한 12/17 20:30·21:00 3건 제거
before=len(d['lives'])
d['lives']=[l for l in d['lives'] if not (l['date']=='2026-12-17' and l['time']<='21:00')]
print('lives removed',before-len(d['lives']))

# 3) 12/24 신규 보충
new=[
 {"id":"lv-20261224-62851","date":"2026-12-24","time":"08:30","platform":"카카오 쇼핑라이브",
  "title":"메리위칙! WITH 잇섭 / 유아세제 외 4종 LIVE","tag":"~UP TO 43% + 사은품",
  "note":"[위칙] 베이비 라인 세제/세정제/섬유유연제 BEST 모음전 35,000원 · 무료배송",
  "url":"https://shoppinglive.kakao.com/live/62851",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261214155536_41182f864daa43d49258e9b2c54058a9.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261224-2092213","date":"2026-12-24","time":"10:00","platform":"네이버 쇼핑라이브",
  "title":"[CJ웰케어]🔔메리 웰케어마스! 크리스마스 건강 쇼핑 파티🎉","tag":"사은품 빵빵🎁 혜택 라이브",
  "note":"CJ웰케어 스토어 · CJ 바이오코어 500억 보장 유산균 90캡슐(6개월분) 388,000원 · 슈퍼적립",
  "url":"https://shoppinglive.naver.com/livebridge/2092213",
  "image":"https://g-selected.pstatic.net/MjAyNjExMjZfMTk5/MDAxNzk1NjYwNzkwMjgw.Pg6ESdBJRn3C4_WI7xn9NYCJEKvounONShidWtChiO8g.8WfAQV9aKsAT6c3ij-aNw-nrdZIm1iklx1boGoi3hQgg.JPEG/image.jpg"},
 {"id":"lv-20261224-2131206","date":"2026-12-24","time":"10:00","platform":"네이버 쇼핑라이브",
  "title":"연휴 전 마지막 배송🚚 투뿔한우&스테이크 홀리데이 마지막 특가 라이브⛄","tag":"연휴 전 마지막 배송특가🚚",
  "note":"엄마네한우 · 1등급 한우 꽃등심 갈비살 투뿔 골라담기 소고기 선물세트 99,000원",
  "url":"https://shoppinglive.naver.com/livebridge/2131206",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMTRfMjYz/MDAxNzk3MjMyNTQ2MDQw.IDP_JQmPCvK_qjjSaPlKoGpIs16_MRLlDNLFa40ge70g.ja3Fs3e6HU1dxypRom_OGGcCq0kKPlIgNbAOjNZ5xLAg.JPEG/image.jpg"},
 {"id":"lv-20261224-2128756","date":"2026-12-24","time":"10:00","platform":"네이버 쇼핑라이브",
  "title":"일상 속에 스며든 호그와트의 설렘 해리포터x오설록 한정 에디션","tag":"해리포터x오설록 한정 에디션",
  "note":"호그와트 티 베리에이션 기숙사 세트(티 베리에이션 30 + 담요 + 머그 + 텀블러) 122,000원",
  "url":"https://shoppinglive.naver.com/livebridge/2128756",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMTFfMjY3/MDAxNzk2OTcyNTIwNDgx.uu1anoHhq1vF4hAW94Qv4-1GEI41XC7mNiCyO8jj_qUg.cRuD8j9UzOdpgkoAD3aondjMJ_OWDKlX2b5vfCqb7jcg.PNG/image.png"},
 {"id":"lv-20261224-62585","date":"2026-12-24","time":"10:00","platform":"카카오 쇼핑라이브",
  "title":"농협 한우 구이 홈파티 세트 / 크리스마스 선물추천 특가","tag":"주문인증 커피 기프티콘 증정",
  "note":"농협안심한우 1등급 '구이의 정석' 세트 600g(등심 300g+갈비살 150g+채끝 150g) 69,800원 · 무료배송",
  "url":"https://shoppinglive.kakao.com/live/62585",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261203151121_1429ea3ce73e45ff99891ecf80e3fb42.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261224-62860","date":"2026-12-24","time":"10:00","platform":"카카오 쇼핑라이브",
  "title":"느솜 티니핑 저당 꿀떡 외 / 저당 설기 7종 골라담기","tag":"구매인증 10명 기프티콘 증정",
  "note":"티니핑 저당 꿀떡·저당 설기 7종 골라담기 29,900원(당 3.8g) · 무료배송",
  "url":"https://shoppinglive.kakao.com/live/62860",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209104226_78f11f1a93ab406cb5b77563ebc2b91a.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261224-62786","date":"2026-12-24","time":"10:00","platform":"카카오 쇼핑라이브",
  "title":"[피터래빗] 크리스마스 / 쿠키 & 웨이퍼 과자 선물","tag":"구매 인증시 웨이퍼세트 증정",
  "note":"크리스마스 쿠키 웨이퍼 그린 5입 선물세트 11,900원 · 무료배송",
  "url":"https://shoppinglive.kakao.com/live/62786",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261207182028_18285225fc794abaa0e460b792f9a6d8.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261224-62713","date":"2026-12-24","time":"10:00","platform":"카카오 쇼핑라이브",
  "title":"MERRY 널담 크리스마스 / 올해의 인기 베이커리 특가!","tag":"전 고객 사은품 증정",
  "note":"널담 고단백 저당 베이글/바게트 12종 12+12 총 24개 골라담기 78,900 → 30,900원(60%) · 무료배송",
  "url":"https://shoppinglive.kakao.com/live/62713",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261207154344_609c27baf1bf4ad398e57778e0440244.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261224-2090571","date":"2026-12-24","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍]🔥마장동 투뿔한우🔥크리스마스 특가 투뿔한우 최대 77% 할인","tag":"오늘 출발, 내일 도착",
  "note":"화려한우 · 투뿔 숙성한우 갈비살 구이용 소고기 선물세트 109,900원 외",
  "url":"https://shoppinglive.naver.com/livebridge/2090571",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMTdfMjA0/MDAxNzk3NDg5MjAxOTY2.8F9VXnznuKOoNbK97ovVptVb23w6Gbn0RvDakEP0r-Qg.lGrb1RX7I8U98ysOL9l8-wLKOvWZH6KGcFDqSE706gwg.PNG/image.png"},
 {"id":"lv-20261224-2095884","date":"2026-12-24","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"[블루밍데이즈] ~54% 도스 안아픈 아기 어린이 칫솔","tag":"안아픈 솜털모 유아칫솔 특가",
  "note":"도스 유아 어린이칫솔 1단계 어금니칫솔 12개 46,800원",
  "url":"https://shoppinglive.naver.com/livebridge/2095884",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMTFfMjE2/MDAxNzk2OTc5MzIxNjMy.5ifJ678M9LtYSgQzg4aHF-IY3Pyl9_HjdoBXfXC_wHog.3vS13SqWw6gSLONYub5BkA3EvjCnvV_39BZjZUr0OK4g.JPEG/image.jpg"},
 {"id":"lv-20261224-2127378","date":"2026-12-24","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"아기띠의 새로운 기준, 다이얼핏 MAX & PRO 12월 쇼핑 LIVE","tag":"1시간 타임딜 온라인최저가",
  "note":"허그파파 다이얼핏 MAX 아기띠 519,000원",
  "url":"https://shoppinglive.naver.com/livebridge/2127378",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMTVfMjc0/MDAxNzk3MzA4OTM1NjEx.yo-DVr49rGJxJuUXFW6Yg32DGcN-GOEhveKPJ7uIZSIg.ButEoYFfOYvv4BOI62H_dN67-Y1K0Ur1SypweAd_Bhgg.JPEG/image.jpg"},
 {"id":"lv-20261224-2089409","date":"2026-12-24","time":"11:00","platform":"네이버 쇼핑라이브",
  "title":"🔥[~64%]올해 마지막 라이브! 바이오메라 BEST템 총.출.동🔥","tag":"오늘만 드리는 혜택",
  "note":"바이오메라 프로바이오틱스 키즈 아기 어린이 유산균 310,000원(비타민D3K2·키즈DHA오메가3 증정) 외",
  "url":"https://shoppinglive.naver.com/livebridge/2089409",
  "image":"https://g-selected.pstatic.net/MjAyNjEyMTZfMTA1/MDAxNzk3Mzg1MTk1MDkx.TuPxY4KGsZ8jyz4r3zYr6fCZ9pbfMWvPOtPiifVI7skg.bC0iqymsCK64UuQI61ba7odxNS_27pQysL5syXTLO8cg.JPEG/image.jpg"},
 {"id":"lv-20261224-63026","date":"2026-12-24","time":"11:00","platform":"카카오 쇼핑라이브",
  "title":"윤영근의착한나물 / 연말특가 라이브!","tag":"2세트 이상 주문 시 +1봉",
  "note":"윤영근의 착한나물 4팩 세트(곤드레·유채나물·시래기·취나물) 13,000원 · 무료배송",
  "url":"https://shoppinglive.kakao.com/live/63026",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261215132455_8a8da26067654273b9120532c6a879bf.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261224-2128758","date":"2026-12-24","time":"18:00","platform":"네이버 쇼핑라이브",
  "title":"일상 속에 스며든 호그와트의 설렘 해리포터x오설록 한정 에디션","tag":"해리포터x오설록 한정 에디션",
  "note":"호그와트 티 베리에이션 기숙사 세트(티 베리에이션 30 + 담요 + 머그 + 텀블러) 122,000원",
  "url":"https://shoppinglive.naver.com/livebridge/2128758",
  "image":"https://g-selected.mstatic.net/x".replace('mstatic','pstatic')},
 {"id":"lv-20261224-62880","date":"2026-12-24","time":"20:30","platform":"카카오 쇼핑라이브",
  "title":"밥도둑밑반찬12종 / 한국인밥상필수","tag":"구매인증 이벤트",
  "note":"밥도둑 밑반찬 12종 골라담기 19,900원(양념깻잎 1kg+양념고추지 1kg 외) · 무료배송",
  "url":"https://shoppinglive.kakao.com/live/62880",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209173857_a9eb7f2f3c274c13bd143fcb657073c4.jpg?type=thumb&opt=R1080x1080"},
]
# fix 2128758 image (실제 bridge backgroundImageUrl)
new[13]['image']="https://g-selected.pstatic.net/MjAyNjEyMTFfMjI2/MDAxNzk2OTcyNTc1Nzg5.ENWSmfJUay96vhpXKNu3l2JoxvimzCmDunjUWrF3WLkg.FwQdXiYTXIVc2tmldkFvMi4tTTA1mlf4q04l-H49z-0g.PNG/image.png"

have={l['id'] for l in d['lives']}
added=[l for l in new if l['id'] not in have]
d['lives'].extend(added)
d['lives'].sort(key=lambda x:(x['date'],x['time'],x['id']))
print('lives added',len(added),'total',len(d['lives']))

d['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:%S+09:00')
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('updatedAt',d['updatedAt'])
