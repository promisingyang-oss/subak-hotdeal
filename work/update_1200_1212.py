import json, shutil, datetime
from zoneinfo import ZoneInfo

P = 'deals.json'
shutil.copy(P, 'work/deals.before.1212_1200.json')
d = json.load(open(P))

now = datetime.datetime.now(ZoneInfo('Asia/Seoul')).replace(second=0, microsecond=0)
NOW = now.strftime('%Y-%m-%d %H:%M')
UPD = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

notes = {
 "new-20261208-1": "오늘의집: 59,800원·27%(82,000원)·무료배송(제주/도서 5,000원)·리뷰 454·구매 5위·12/14(월) 출발·12/16(수) 이내 93% → 유지",
 "new-20261204-01": "오늘의집: 67,500원·24%(89,700원)·무료배송(제주/도서 5,000원)·리뷰 3·구매 18위·12/14(월) 출발·12/16(수) 이내 90% → 유지",
 "new-20261202-08": "29CM: 20,930원·58%(49,800원)·배송 3,000원(6만원↑ 무료·제주/도서 5,000원 추가)·리뷰 1(5.0) → 유지",
 "new-20261201-07": "무신사: 12,900원·39%(21,000원)·후기 20(5.0)·1,500원 최대 적립 → 유지",
 "new-20261201-08": "무신사: 12,900원·39%(21,000원)·후기 47(4.8)·최저가 도전 → 유지",
 "new-20261129-37": "카카오톡딜: 28,500원~·13%(33,000원)·무료배송·리뷰 27·누적구매 819 → 유지",
 "new-20261129-30": "오늘의집: 43,500원·36%(68,000원)·무료배송·리뷰 1,209·구매 6위·12/14(월) 출발·12/16(수) 이내 95% → 유지",
 "new-20261129-29": "오늘의집: 11,900원·40%(19,900원)·무료배송·리뷰 1,697·구매 5위(탄산음료)·12/16(수) 이내 83% → 유지",
 "new-20261129-25": "무신사: 120,340원·50%(239,000원)·최저가 도전·2,500원 적립 → 유지",
 "new-20261201-10": "오늘의집: 23,900원·46%(45,000원)·무료배송·12/15(화) 이내 도착 → 유지",
 "new-20261129-20": "오늘의집: 21,900원·21%(27,900원)·무료배송·12/16(수) 이내 88% → 유지",
 "new-20261129-19": "오늘의집: 24,900원·49%(49,000원)·특가·무료배송·12/16(수) 이내 95% → 유지",
 "new-20261129-18": "오늘의집: 82,000원·24%(109,000원)·특가·무료배송·리뷰 5,111·12/16(수) 이내 93% → 유지",
 "new-20261201-19": "G마켓: 기존가 25,800원·5% → 24,510원 쿠폰가·무료배송(CJ) → 유지",
 "new-20261129-06": "오늘의집: 5,200원·20%(6,500원)·배송 3,000원(3만원↑ 무료)·12/16(수) 이내 99% → 유지",
 "new-20261129-05": "오늘의집: 108,900원·12%(125,000원)·무료배송(제주/도서 6,000원)·12/14(월) 출발·12/15(화) 이내 → 유지",
 "ohou-new-13": "오늘의집: 13,000원·19%(16,200원)·무료배송·12/18(금) 이내 92% → 유지(도착 예정일 12/17→12/18)",
 "ohou-new-12": "오늘의집: 11,900원·27%(16,500원)·배송 3,500원 선결제·주문제작·12/16(수) 이내 99% → 유지",
 "new-20261201-20": "G마켓: 기존가 17,600원·20% → 14,080원 할인가·배송 3,000원(3만원↑ 무료)·12/15(화) 출발 예정 → 유지",
 "ohou-new-10": "오늘의집: 13,230원·44%(23,900원)·무료배송·리뷰 588·12/16(수) 이내 93% → 유지",
 "ohou-new-09": "오늘의집: 17,000원·39%(28,000원)·배송 3,000원(7만원↑ 무료)·제주/도서 배송 불가·12/16(수) 이내 88% → 유지",
 "new-20261201-14": "G마켓: 기존가 26,500원·20% → 21,200원 쿠폰가·무료배송(한진)·오늘출발 마감·12/14(월) 출발 예정 → 유지",
 "ohou-new-07": "오늘의집: 33,900원·57%(79,200원)·특가·무료배송·리뷰 293·구매 3위·12/16(수) 이내 94% → 유지",
 "ohou-new-06": "오늘의집: 11,800원·7%(12,800원)·무료배송·리뷰 19·12/17(목) 이내 99% → 유지",
 "ohou-new-05": "오늘의집: 63,000원·35%(98,000원)·특가·무료배송·리뷰 1,727·구매 1위·12/16(수) 이내 94% → 유지",
}

cnt = 0
seen = set()
for x in d['deals']:
    if x['id'] in notes:
        x['sourceNote'] = (x.get('sourceNote') or '') + " · " + NOW + " 재확인(" + notes[x['id']] + ")"
        x['checked'] = NOW
        cnt += 1
        seen.add(x['id'])
missing = set(notes) - seen
assert not missing, missing

# 이미 시작한 오늘 방송 제거 (11:30 돈시몬·삼립호빵)
before = len(d['lives'])
d['lives'] = [l for l in d['lives'] if l['id'] not in ('lv-20261212-2', 'lv-20261212-4')]
removed = before - len(d['lives'])

K = '카카오 쇼핑라이브'
new_lives = [
 dict(id='lv-20261213-213', date='2026-12-13', time='17:00', platform=K,
      title='부사사과~거창직송! "AI비파괴 당도선별&보장"',
      tag='알림받기 · 부사사과 2kg 1박스 5명 증정', note='단골아저씨 · 경남 거창 부사사과 3kg(12~15과) 외 비파괴 당도선별(12브릭스 이상) 아삭한 제철 사과 · 혜택가 방송 중 공개',
      url='https://shoppinglive.kakao.com/live/62657',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261202181046_c210da65eb21461d99ac802ef3d36202.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261213-214', date='2026-12-13', time='20:30', platform=K,
      title='키성장 아이클타임 홀리몰리 ~68% 초특가',
      tag='알림받기 · 카쇼라 단독 구성', note='두드림 공식 스토어 · 키성장 아이클타임 영양제 외 오메가3젤리·비타민·아연면역·유산균·철분 33,900원~ · 카쇼라 단독 특가',
      url='https://shoppinglive.kakao.com/live/62271',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261123122935_0d0611c4f0eb4564bd716b7c89e32cd8.png%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261214-1132', date='2026-12-14', time='11:00', platform=K,
      title='사과선물 세트 + 구매인증 이벤트',
      tag='알림받기 · 구매인증 10분 사은품', note='과일특공대 · 경북 정품 청송 사과 선물세트(10~15과) · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62945',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261211171821_456637b8eaa04848832fbb4a55a60f82.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261214-1133', date='2026-12-14', time='17:00', platform=K,
      title='청정원&종가 브랜드데이 특집 LIVE',
      tag='알림받기 · 12월 최대 할인', note='대상 공식스토어 · 종가 행복이온 포기김치 10kg 2종+총각 400g 외 골라담기 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62345'),
 dict(id='lv-20261214-1134', date='2026-12-14', time='17:00', platform=K,
      title='추운 겨울에는 생강진액 매일 따끈하게 한 잔!',
      tag='알림받기 · 주문인증 이벤트', note='명태잡는날 · 설탕 무첨가 생강진액 1L·2병 외 생강차·과실차 모음전 선물용 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62557'),
 dict(id='lv-20261215-302', date='2026-12-15', time='17:00', platform=K,
      title='홍익상회 춘천닭갈비떡볶이 최대 50% 할인행사!',
      tag='알림받기 · 톡채널 친구추가 5% 할인', note='홍익상회 · 홍익 닭갈비 떡볶이 900g×3팩 대용량 밀키트 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62341',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261124105210_25719dc388094adaac87190ee267934a.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261215-303', date='2026-12-15', time='17:00', platform=K,
      title='쟈뎅 42주년 감사제 라이브 아워티 역대급 혜택~52%',
      tag='알림받기 · 증정 이벤트', note='JARDIN · 쟈뎅 아워티 4P 골라담기 9종 중 3택(총 12P) 1+1+1 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62353',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261124141622_26bfea6ca88e4a958e7885a734a0d28d.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261215-304', date='2026-12-15', time='17:00', platform=K,
      title='HC한우마을 1등급 꽃등심500g 외 로스모음',
      tag='알림받기 · 떡갈비세트 증정', note='홍천한우마을 · 1등급 한우 꽃등심 500g 1팩 외 로스모음 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62736',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261114111541_712703ef9bcb46128a790f6eb61c94ab.png%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261215-305', date='2026-12-15', time='17:00', platform=K,
      title='순살 고등어구이 70g5개입 2분 완성! 노르웨이 고등어',
      tag='알림받기 · 주문인증 이벤트', note='명태잡는날 · 노르웨이 순살 고등어구이 70g 5팩(350g) 가시 제거 반찬 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62744'),
 dict(id='lv-20261216-1132', date='2026-12-16', time='20:30', platform=K,
      title='살부루아 카쇼라 첫 런칭 최대할인57%+사은품 증정!',
      tag='알림받기 · 라이브 한정 사은품', note='레몬쇼핑 · 살부루아 포마스 올리브유 1L 외 엑스트라버진·유기농 올리브유 모음전 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62629'),
 dict(id='lv-20261217-224', date='2026-12-17', time='08:30', platform=K,
      title='설탕 걱정없는 마이노멀 저당 잼&드레싱 외 골라담기',
      tag='알림받기 · 저당 과일잼 증정', note='마이노멀푸드 · 땅콩버터 100%·저당잼 2개 골라담기(딸기·블루베리·초코·애플시나몬·무화과) · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62635',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261208143639_db44384884f24acd89253f77133f79cf.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261217-225', date='2026-12-17', time='08:30', platform=K,
      title='웅진식품 2026 BEST 올해의 신상음료 어워즈',
      tag='알림받기 · 라이브특가+쿠폰', note='웅진식품 · 더 빅토리아 탄산수/탄산음료 20+20(500ml×20펫·350ml×24캔) · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62758',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261208153045_3d2d5227900b4b93b432739d921977e7.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261217-226', date='2026-12-17', time='10:00', platform=K,
      title='입소문 난 살로만 순살게장 역대급 혜택 라이브',
      tag='알림받기 · 무료배송+구매인증', note='알품게 삼대인천게장 · 깐새우장 25마리내외 1+1 등 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62194',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261119154122_cd6c9efef54946d3ae0bd9eb6270577e.png%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261217-227', date='2026-12-17', time='17:00', platform=K,
      title='한돈도깨비살주물럭 200g5팩 총 1kg',
      tag='알림받기 · 떡갈비세트 증정', note='홍천한우마을 · 한돈 도깨비살 주물럭 200g×5팩(1kg) · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62737',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261204171016_d1e048dbeecc45eba73047f456472ab5.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261217-228', date='2026-12-17', time='17:30', platform=K,
      title='[구스토루] 엑스트라 버진 올리브 오일 (이탈리아산)',
      tag='알림받기 · 쇼핑백 증정', note='우아한 그녀 · GUSTOLU 엑스트라버진 올리브오일 500ml 선물세트 3개 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62927',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20260522171310_3a97c33e8d804d77b4def13d3953079b.png%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261217-229', date='2026-12-17', time='19:00', platform=K,
      title='설로인 12월 크리스마스 선물같은 라이브 특가',
      tag='알림받기 · 양곰탕 증정 추첨', note='설로인 · 1++ 숙성한우 선물 세트 800g(꽃등심+로스등심+채끝+깍둑등심) · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62703'),
 dict(id='lv-20261217-230', date='2026-12-17', time='20:30', platform=K,
      title='"칼집약단밤" 구우면톡! 겨울간식 베스트',
      tag='알림받기 · 구매인증&소통왕 이벤트', note='단골아저씨 · 2026년 햇 칼집약단밤 1kg 외 노란 황금속살 알밤 · 방송 중 혜택가 공개',
      url='https://shoppinglive.kakao.com/live/62656'),
]

existing = {l['id'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in existing, nl['id']

d['lives'].extend(new_lives)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))
d['updatedAt'] = UPD

json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))

import collections
print('NOW', NOW, 'UPD', UPD)
print('verified', cnt, 'lives removed', removed, 'lives added', len(new_lives))
print('deals', len(d['deals']), 'lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print(sorted(collections.Counter(x['checked'] for x in d['deals']).items()))
