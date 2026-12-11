import json
from collections import Counter

P = 'deals.json'
d = json.load(open(P, encoding='utf-8'))
T = '2026-12-12 00:22'

# 1) 핫딜: 실제 페이지에서 확인한 19건 checked 갱신 (오늘의집 14 · G마켓 3 · 무신사 1 · 29CM 1)
notes = {
 # 오늘의집 (14) - 모두 가격 유지, 도착 예정일만 이동
 'new-20261208-6': '오늘의집: 18,500원·28%(25,900원)·무료배송(제주/도서 3,000원)·리뷰 3·12/16(수) 이내 90% → 유지',
 'new-20261206-01': '오늘의집: 12,300원·75%(49,900원)·특가·무료배송·리뷰 199·구매 15위(과일)·12/14(월) 출발·12/17(목) 이내 81% → 유지',
 'new-20261203-01': '오늘의집: 13,500원·54%(29,900원)·무료배송(제주/도서 배송불가)·구매 13위(만두)·12/16(수) 이내 93% → 유지',
 'new-20261207-1': '오늘의집: 53,900원·21%(69,000원)·무료배송·리뷰 927·12/14(월) 출발·12/16(수) 이내 91% → 유지',
 'new-20261130-11': '오늘의집: 28,900원·32%(42,900원)·무료배송(제주/도서 5,000원)·12/14(월) 출발·12/15(화) 이내 → 유지',
 'new-20261130-12': '오늘의집: 47,900원·36%(76,000원)·무료배송(제주/도서 3,000원)·12/14(월) 출발·12/15(화) 이내 → 유지',
 'new-20261208-5': '오늘의집: 25,900원·43%(45,900원)·무료배송(제주/도서 5,000원)·구매 14위(치즈)·12/16(수) 이내 94% → 유지',
 'new-20261204-02': '오늘의집: 10,900원·27%(15,000원)·무료배송·12/14(월) 출발·12/15(화) 이내 → 유지',
 'new-20261129-02': '오늘의집: 41,800원·47%(79,800원)·특가·무료배송·리뷰 4,882·12/16(수) 이내 86% → 유지',
 'ohou-new-03': '오늘의집: 24,900원·34%(37,800원)·무료배송(제주/도서 5,000원)·12/16(수) 이내 80% → 유지',
 'ohou-new-02': '오늘의집: 16,900원·50%(34,000원)·무료배송·리뷰 56·12/14(월) 출발·12/17(목) 이내 99% → 유지',
 'ohou-new-01': '오늘의집: 123,440원·29%(174,000원)·무료배송·리뷰 89·12/14(월) 출발·12/16(수) 이내 87% → 유지',
 'new-20261209-2': '오늘의집: 20,160원·19%(25,000원)·무료배송(제주 4,000원)·12/14(월) 출발·12/15(화) 이내 → 유지',
 'new-20261205-01': '오늘의집: 8,900원·69%(28,800원)·무료배송·리뷰 11,988·12/14(월) 출발·12/16(수) 이내 90% → 유지',
 # G마켓 (3) - 모두 유지
 'new-20261205-04': 'G마켓: 20,720원 쿠폰가·74%(79,900원)·무료배송(한진)·12/15(화) 출발 예정·12/16(수) 도착 93% → 유지',
 'new-20261129-32': 'G마켓: 12,760원 쿠폰가·12%(14,500원)·무료배송(CJ)·주말이라 12/14(월) 출발 예정·12/15(화) 도착 97% → 유지',
 'new-20261129-12': 'G마켓: 12,920원·15%(15,200원)·12/17(목) 출발 예정·12/18(금) 도착 80% → 유지',
 # 무신사 (1)
 'new-20261203-07': '무신사: finalPrice 63,000원·45%(115,000원)·결산 빅세일·후기 6(4.8)·12/16(수) 도착 예정 → 유지',
 # 29CM (1)
 'cm29-07': '29CM: 42,900원·16%(50,900원)·조건부 무료배송(3,000원/7만원↑)·리뷰 10 → 유지',
}

hit = set()
for x in d['deals']:
    if x['id'] in notes:
        x['checked'] = T
        sn = x.get('sourceNote', '')
        x['sourceNote'] = (sn + ' · ' if sn else '') + f'2026-12-12 00:22 재확인({notes[x["id"]]})'
        hit.add(x['id'])
print('deals updated', len(hit), 'missing', set(notes) - hit)

# 2) 라이브 보충
new_lives = [
 {'id':'lv-20261215-119','date':'2026-12-15','time':'08:30','platform':'네이버 쇼핑라이브',
  'title':'[블루밍데이즈] 프로퍼홀리데이 라이브 🎁Npay 최대 2만 원🎁',
  'tag':'🎁Npay 최대 2만원 증정',
  'note':'[프로퍼마켓] 올리브 서리태콩물두유 190ml 10개 41,000원 → 31,900원(22%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2102348',
  'image':'https://g-selected.pstatic.net/MjAyNjEyMDlfMjEx/MDAxNzk2NzkzNTEzNjE2.YUPYXI_mRoh8NR7NmNObTq2lmUp1KNMWnURBIqvjhWgg.WpNd8xT3Ou-OTKLTPHB-KEMkwKlniPn9AUog6c5eHXsg.JPEG/image.jpg?type=f320_480_q90'},
 {'id':'lv-20261215-120','date':'2026-12-15','time':'09:00','platform':'네이버 쇼핑라이브',
  'title':'[CJ제일제당] 햇반 잡곡 비비고 김치 만두까지! 맛잘알 LIVE 특가',
  'tag':'맛잘알 LIVE 특가',
  'note':'햇반 잡곡 작은공기 130g 24개(잡곡·발아현미·흑미·100%현미 각 6) 53,320원 → 22,900원(57%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2123694',
  'image':'https://g-selected.pstatic.net/MjAyNjEyMTBfMjMy/MDAxNzk2OTEyOTk1MDA1.uqzL9Uoszzx-l4Mm7frprd80-7wgg7JZbDVYA5fDhrwg.ln4OmbU_xsBZnJBPUEhvileREjLrom3NQc2Fie_6DLYg.JPEG/image.jpg?type=f320_480_q90'},
 {'id':'lv-20261217-221','date':'2026-12-17','time':'10:00','platform':'카카오 쇼핑라이브',
  'title':'그린핑거&베베그로우 콩양이 런칭 기념 라이브',
  'tag':'선착순 젖병가방 증정 찬스',
  'note':'유한킴벌리 · [신상/베베그로우] 2027년 콩양이 에디션 젖병+젖꼭지 2입/6입 세트 외 · 혜택가 공개 예정',
  'url':'https://shoppinglive.kakao.com/live/62700',
  'image':'https://t1.kakaocdn.net/shoppinglive/live_page/content/cover_image/portrait/20261209134431_e4a1f3f995bf40c9bab4df142f4ba2f2.jpg?type=thumb&opt=R1080x1500'},
 {'id':'lv-20261217-222','date':'2026-12-17','time':'11:30','platform':'카카오 쇼핑라이브',
  'title':'몰리멜리 라이브데이 연말결산 BIG SALE',
  'tag':'톡채널 추가 시 2,000원 할인',
  'note':'몰리멜리 겨울신상베스트 유아상하복·원피스·맨투맨·팬츠·아우터·등원룩·방한룩 · 혜택가 공개 예정',
  'url':'https://shoppinglive.kakao.com/live/62663',
  'image':'https://t1.kakaocdn.net/shoppinglive/live_page/content/cover_image/portrait/20261209105630_68c199901bce48e8a39f5a9568fad6f5.jpg?type=thumb&opt=R1080x1500'},
 {'id':'lv-20261217-223','date':'2026-12-17','time':'11:30','platform':'카카오 쇼핑라이브',
  'title':'페넬로페 기저귀 팬티/밴드 씬씬씬플러스/뉴미라클',
  'tag':'밤새굿잠 구매 시 키링 증정',
  'note':'페넬로페 낮밤기저귀·밤새굿잠 팬티/밴드 모음전 · 혜택가 공개 예정',
  'url':'https://shoppinglive.kakao.com/live/62694',
  'image':'https://t1.kakaocdn.net/shoppinglive/live_page/content/cover_image/portrait/20261203172603_f3a59642f5b0438a94989f1436f67e83.jpg?type=thumb&opt=R1080x1500'},
 {'id':'lv-20261218-1','date':'2026-12-18','time':'10:30','platform':'네이버 쇼핑라이브',
  'title':'홀리데이+세일 에스클래스 그로우업 맥스🎅',
  'tag':'홀리데이+세일 · 키성장 영양',
  'note':'서울대 위바이옴 에스클래스 그로우업 맥스 키성장 한삼덩굴추출분말 HSy2 28포 265,000원 → 220,000원(16%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2088879',
  'image':'https://g-selected.pstatic.net/MjAyNjExMTZfMTgy/MDAxNzk0ODA0MDQyMDc4.Vq6ENiCxMYxW5z3jDsUT8cQ2bigWtR3sbdCqI_eA3nwg.yLjw7jSTrMvO9CkwhjSY-cEvxhunM57VlpcQj_HJqxYg.PNG/image.png?type=f320_480_q90'},
 {'id':'lv-20261218-2','date':'2026-12-18','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[맘키즈클럽]🎄홀리데이 선물 연합전! 한도 없는 10% 적립까지🎁',
  'tag':'한도 없는 10% 적립 · 홀리데이 쿠폰',
  'note':'정토이즈 독일 마블트리 아기 장난감(3~10개월·돌아기) 344,850원 → 217,900원(36%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2085802',
  'image':'https://g-selected.pstatic.net/MjAyNjEyMDFfMjY4/MDAxNzk2MTEwODQ5OTQ0.KAeVp-MATS0AsM7_4Zx8Jwx3k-yRPxmQYqU1ZUNFBkMg.Bes_zpK4juM35zhZ5FMMNJ2xwq39rSTpkYLR5VIlXI0g.PNG/live_up1.png?type=f320_480_q90'},
 {'id':'lv-20261218-3','date':'2026-12-18','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍데이즈] 🏆엄빠감사제 라이브 3부🏆',
  'tag':'📢전 제품 최대 70% 특가',
  'note':'프랭클린 아기 세탁세제 무향 리필 1L 42,000원 → 12,900원(69%) · 배송 3,000원',
  'url':'https://shoppinglive.naver.com/livebridge/2095127',
  'image':'https://g-selected.pstatic.net/MjAyNjEyMDRfMjcz/MDAxNzk2MzY5MjExMTY0.XUK8eFcZIiz5ddYAKYImQlwtBCneC83I3lF31y2xlAog.HwFZjwbD1t4HNysp1IdfxppJkx11b-m1ze9V5q_0rYog.JPEG/image.jpg?type=f320_480_q90'},
 {'id':'lv-20261218-4','date':'2026-12-18','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍데이즈] 퓨어잇 아이과자🍟김 🌟할인+증정+무배 해피데이😊',
  'tag':'무조건 무료배송 · 할인+증정',
  'note':'퓨어잇 유기농 아이 간식 롱스틱 6봉 외 10종(떡뻥·과일칩) 22,000원 → 14,900원(32%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2095889',
  'image':'https://g-selected.pstatic.net/MjAyNjExMTFfMjEg/MDAxNzk0MzgzNzc3NDIy.YqBNHdynK3RVAs5tHAoauzvCVNCGppoAwGLebA7Z9PUg.PWACNHh0kanQcZcNhaRnqISK6ZLPzSw1Kudbc3EKU3sg.JPEG/image.jpg?type=f320_480_q90'},
 {'id':'lv-20261218-5','date':'2026-12-18','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍] 아이링고 크리스마스 선물🎄 라이브 특가+사은품🎁',
  'tag':'라이브 특가 + 사은품',
  'note':'아이링고 어메이징 스토리2 1650pcs 블럭장난감 499,000원 → 409,000원(18%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2098335',
  'image':'https://g-selected.pstatic.net/MjAyNjExMTNfMjY3/MDAxNzk0NTM1MjM0MjU5.Je1dCPbP_DV9458arR8wJwvJ4i1FBVJPXZ_wZT12GtYg.2MJoO3nQICoSkFc4Fb2J9TKdjN2Fcd2qR16nIxR-0I4g.PNG/image.png?type=f320_480_q90'},
 {'id':'lv-20261218-6','date':'2026-12-18','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'홀리데이특집🎄맘카페엔 벌써 다 쓰는 진짜 국민병풍 🖼️훈민출판사',
  'tag':'홀리데이특집 · 세이펜 호환',
  'note':'엄마랑 벽그림 병풍 플러스 8단(영어단어 480개·안전거울 포함) 99,000원 → 84,000원(15%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2121686',
  'image':'https://g-selected.pstatic.net/MjAyNjA3MjdfOTkg/MDAxNzg1MTQwNjgwODI1.AedBAXf9Dvp3Hjbk6w2DXleBsWlv8XZ1OgUhEYmulaog.GSt1enbMuI37DCndG5PaTeiQ26EG_nAuJ4QaQ3tKeoQg.PNG/image.png?type=f320_480_q90'},
 {'id':'lv-20261218-7','date':'2026-12-18','time':'11:00','platform':'네이버 쇼핑라이브',
  'title':'[블루밍] 2026연말결산🏆재구매 1위 유산균 역대급 혜택🔥',
  'tag':'🎁키클타임FGO 1박스 증정(12/11~12/13)',
  'note':'바이오메라 프로바이오틱스 키즈 1년 보장세트(우유/딸기/블루베리) 744,000원 → 315,000원(57%) · 무료배송',
  'url':'https://shoppinglive.naver.com/livebridge/2089407',
  'image':'https://g-selected.pstatic.net/MjAyNjEyMDdfMjE3/MDAxNzk2NjIyNjQ3MzM4.RdmFRb9pkuDMem8DP1swoPVOMaQ0uVGG6HE2m6S8h2Mg.saOBLBP6gKGy3TFG-njdSgk9OVSP6IusHdEvRNzKqsIg.JPEG/image.jpg?type=f320_480_q90'},
 {'id':'lv-20261218-8','date':'2026-12-18','time':'20:30','platform':'네이버 쇼핑라이브',
  'title':'[하겐다즈] 연말 홈파티 디저트 ~50% 특가+증정까지!',
  'tag':'~50% 특가 + 증정',
  'note':'컬리N마트 · 하겐다즈 아이스크림 연말 홈파티 특가전 · 혜택가 공개 예정',
  'url':'https://shoppinglive.naver.com/livebridge/2127633',
  'image':'https://g-selected.pstatic.net/MjAyNjEyMTBfODQg/MDAxNzk2ODkyNzU5NzAy.bGa8e0Ek4CUO-sz_4PNuePZLWWT8xxqAsyn3IWzhzp0g.OKgZVME-v4J-AU1lCU11_x3STkYWz4hEyqIiaNqOz_Ug.PNG/live_up1.png?type=f320_480_q90'},
]

ids = {x['id'] for x in d['lives']}
for nl in new_lives:
    assert nl['id'] not in ids, nl['id']
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda x: (x['date'], x['time']))
# 안정 정렬 유지 확인: 같은 시간 내 기존 순서 보존됨(파이썬 sort는 안정)

# 3) 오즈키즈 12/12 라이브 표기 갱신(가격 인하 반영)
for x in d['lives']:
    if x['id'] == 'lv-20261212-1':
        x['note'] = '오즈키즈 키즈 방한화 유아 방한 부츠 아기 패딩 49,900원 (51%·102,000원) · 무료배송 (12/12 00시 확인)'

d['updatedAt'] = '2026-12-12T00:22:00+09:00'
d['livesUpdatedAt'] = '2026-12-12T00:22:00+09:00' if 'livesUpdatedAt' in d else d.get('livesUpdatedAt')
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

print('deals', len(d['deals']), 'lives', len(d['lives']))
print(Counter(x['checked'] for x in d['deals']))
print(Counter(x['date'] for x in d['lives']))
