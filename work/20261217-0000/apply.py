import json, io

P = 'subak-hotdeal/deals.json'
d = json.load(open(P, encoding='utf-8'))
NOW = '2026-12-17 00:14'

recheck = {
 'new-20261210-1': '무신사 28,320원·정가 59,000원(52%) 유지·후기 4.3(4)·판매중',
 'new-20261207-03': '무신사 8,030원·정가 29,900원(73%) 유지·후기 5.0(5)·판매중',
 'new-20261215-1': '무신사 19,470원·정가 99,900원(81%) 유지·후기 5.0(10)·판매중',
 'new-20261205-01': '오늘의집 8,900원·정가 28,800원(69%) 유지·무료배송·12/21(월) 90%',
 'new-20261214-2': '오늘의집 14,500원·정가 41,000원(64%) 유지·배송 3,000원(3만 이상 무료)·12/21(월) 97%',
 'new-20261205-03': '오늘의집 11,490원·정가 29,900원(61%) 유지·무료배송·12/21(월) 96%',
 'new-20261204-02': '오늘의집 10,900원·정가 15,000원(27%) 유지·무료배송·12/18(금) 이내 도착',
 'new-20261203-05': '무신사 34,320원·정가 79,000원(57%) 유지·판매중',
 'new-20261201-20': 'G마켓 12,320원·기존가 17,600원(30%) 유지·배송 3,000원(3만 이상 무료)·12/18(금) 출발 예정',
 'new-20261201-19': 'G마켓 쿠폰가 24,510원·기존가 25,800원(5%) 유지·무료배송',
 'new-20261201-14': 'G마켓 쿠폰가 19,350원·기존가 26,500원(26%) 유지·무료배송(한진)·오늘출발 오후 3시 전',
 'new-20261201-10': '오늘의집 23,900원·정가 45,000원(46%) 유지·무료배송',
 'new-20261201-09': '오늘의집 16,490원·정가 32,900원(49%) 유지·무료배송',
 'new-20261130-12': '오늘의집 47,900원·정가 76,000원(36%) 유지·무료배송',
 'new-20261129-32': 'G마켓 쿠폰가 11,610원·기존가 14,500원(19%) 유지·무료배송·12/18(금) 도착 97%',
 'new-20261129-20': '오늘의집 21,900원·정가 27,900원(21%) 유지·무료배송',
 'new-20261129-12': 'G마켓 쿠폰가 11,290원·기존가 14,100원(19%) 유지·무료배송·12/21(월) 출발 예정',
 'new-20261129-06': '오늘의집 5,200원·정가 6,500원(20%) 유지·배송 3,000원(3만 이상 무료)',
 'new-20261129-05': '오늘의집 108,900원·정가 125,000원(12%) 유지·무료배송',
 'new-20261129-02': '오늘의집 41,800원·정가 79,800원(47%) 유지·무료배송',
 'ohou-new-13': '오늘의집 13,000원·정가 16,200원(19%) 유지·무료배송',
 'ohou-new-12': '오늘의집 11,900원·정가 16,500원(27%) 유지·배송 3,500원',
 'ohou-new-07': '오늘의집 33,900원·정가 79,200원(57%) 유지·무료배송',
 'ohou-new-04': '오늘의집 36,700원·정가 77,960원(52%) 유지·무료배송',
 'ohou-new-03': '오늘의집 24,900원·정가 37,800원(34%) 유지·무료배송',
 'new-20261214-3': '오늘의집 14,900원·정가 25,800원(42%) 유지·배송 3,000원(4만 이상 무료)',
 'ohou-new-01': '오늘의집 123,440원·정가 174,000원(29%) 유지·무료배송',
 'gmarket-new-01': 'G마켓 16,630원·기존가 28,180원(40%) 유지·배송 3,000원(10만 이상 무료)',
 'new-20261214-4': '오늘의집 26,900원·정가 33,900원(20%) 유지·무료배송',
 'meokkaebi-02': '오늘의집 19,390원·정가 27,900원(30%) 유지·무료배송',
 'meokkaebi-01': '오늘의집 25,900원·정가 41,160원(37%) 유지·무료배송',
 'new-20261214-5': 'G마켓 쿠폰가 9,890원·기존가 11,900원(16%) 유지·무료배송·12/22(화) 출발 예정',
 'new-20261216-1': '오늘의집 12,360원·정가 28,720원(56%) 유지·무료배송',
 'new-20261216-2': '오늘의집 34,900원·정가 50,900원(31%) 유지·무료배송',
}

n = 0
targets = [x for x in d['deals'] if x['checked'] == '2026-12-16 22:09']
missing = [x['id'] for x in targets if x['id'] not in recheck]
assert not missing, missing
assert len(targets) == 34, len(targets)
for x in targets:
    x['checked'] = NOW
    x['sourceNote'] = x['sourceNote'].rstrip() + ' · 12/17 00:14 재확인(%s) → 유지' % recheck[x['id']]
    n += 1

NAVER = 'https://shoppinglive.naver.com/livebridge/'
new_lives = [
 # 네이버 쇼핑라이브 · 12/23 (키즈)
 dict(id='lv-20261223-2087256', date='2026-12-23', time='10:00', platform='네이버 쇼핑라이브',
      title='💕크리스마스 특집 더블하트 연말결산 베스트어워즈💕', tag='🎁LIVE 네이버 홀리데이 쿠폰혜택',
      note='더블하트 모유실감 3세대 헬로베이비 뽀양이 160ml 트윈세트(젖병2+젖꼭지2)+멀티면봉 400개입 67,800원 → 49,200원(27%) · 무료배송',
      url=NAVER+'2087256',
      image='https://g-selected.pstatic.net/MjAyNjEyMDhfMjYx/MDAxNzk2NzExMDA2MTk0.54T6RxGrej7sIPgjiZrvKAHm7YEDcyFdK9AQ_eeMc1Yg.crSXwwytXedEbUusH3mW-NPzyw984WGJ2_hH6zrICnEg.JPEG/image.jpg?type=f320_480_q90'),
 dict(id='lv-20261223-2112814', date='2026-12-23', time='10:00', platform='네이버 쇼핑라이브',
      title='크리스마스 선물 도착!🎅 팸퍼스 최대 43% 할인 특가 라이브❤️', tag='',
      note='팸퍼스 NEW 엔젤브리즈 팬티형 기저귀 5단계 3박스 6팩(총432매) 311,400원 → 207,800원(33%) · 무료배송',
      url=NAVER+'2112814',
      image='https://g-selected.pstatic.net/MjAyNjEyMTVfMzIg/MDAxNzk3MzE3NzgzMDYz.HaLZz2g8KpI0Oi5D6FdfKy0zxrYsrTCiKTA8n5-6Bqgg.aFFUFo0-tamazTE-nPcLGqO50iEs4W9PadsHSO3Za1Yg.JPEG/image.jpg?type=f320_480_q90'),
 dict(id='lv-20261223-2096584', date='2026-12-23', time='10:30', platform='네이버 쇼핑라이브',
      title='[블루밍]12월 23일 라이브', tag='',
      note='1+1 오가닉그라운드 유기농 아기로션 300ml 신생아 보습 세라마이드 88,000원 → 59,000원(32%) · 배송 3,000원',
      url=NAVER+'2096584',
      image='https://g-selected.pstatic.net/MjAyNjExMTJfMjEy/MDAxNzk0NDQ5Njc1MTg0.ha0_tuWnhC58YCswwYB8hJMc9pYuRTTvUSiXtJPdnhog.AcDK5wBYxmF3wSWBxfyEmNC5oz1a7FskMMf8ZwJ-xF0g.JPEG/image.jpg?type=f320_480_q90'),
 dict(id='lv-20261223-2089467', date='2026-12-23', time='11:00', platform='네이버 쇼핑라이브',
      title='🌲홀리데이+세일🌲하베브릭스x도노도노 기저귀갈이대&아기체육관 핫딜', tag='방송 중 증정 GIFT 🎁',
      note='도노도노 4세대 아기 트롤리 기저귀 갈이대 + 방수패드 세트 225,000원 → 189,000원(16%) · 무료배송 · 위틀스토어',
      url=NAVER+'2089467',
      image='https://g-selected.pstatic.net/MjAyNjEyMTVfMTAy/MDAxNzk3MzAzMjg4NjMz.pqK4HJ9pyVvo5DBRg0ZR6BJa4E3SmDJpfkO_srYb6Owg.QefZEqIUHr3syJs2En4IiGqwChnCMnZqiYuiJu1J90Mg.JPEG/image.jpg?type=f320_480_q90'),
 dict(id='lv-20261223-2102729', date='2026-12-23', time='15:00', platform='네이버 쇼핑라이브',
      title='[바니하우스]🌞12월 특가🌞 유아매트 핫-딜🔔', tag='',
      note='바니하우스 아기매트 유아 층간소음 셀프시공 항균 빅 폴더매트 240x140 579,000원 → 154,900원(73%) · 무료배송',
      url=NAVER+'2102729',
      image='https://g-selected.pstatic.net/MjAyNjExMTdfMjUg/MDAxNzk0ODc2Mzc5MzE4.uW8aJiGfZIkZUqgPjyj2WCuTh5GsckQg8t5mCcChUDsg.mR9bVAebGdDHtOR1k--MaZ4buz5rT9t4ji7mDfX6USEg.JPEG/image.jpg?type=f320_480_q90'),
 # 네이버 쇼핑라이브 · 12/23 (푸드)
 dict(id='lv-20261223-2089297', date='2026-12-23', time='10:00', platform='네이버 쇼핑라이브',
      title='🔥[블루밍] 연말 홈파티 끝판왕! 보일링씨푸드 특집🔥', tag='',
      note='훈훈수산 보일링 씨푸드 쉬림프 밀키트 보일링크랩 44,900원 → 37,900원(15%) · 배송 3,500원',
      url=NAVER+'2089297',
      image='https://g-selected.pstatic.net/MjAyNjExMDZfMTE3/MDAxNzkzOTI0OTI3NjM0.5nU-e97wZ8It5p4e3OyKSWyit-qswUCXntTVXTETB3gg.jgkA7K4xHdCKuQvnHL3B8KSl7Pd8KtLdJpCOs0Sgic4g.JPEG/image.jpg?type=f320_480_q90'),
 dict(id='lv-20261223-2105125', date='2026-12-23', time='10:00', platform='네이버 쇼핑라이브',
      title='락피도 홀리데이+세일 막차 LIVE🎅🏻💖', tag='',
      note='[네이버단독] 락피도 프로바이오틱스 키즈 면역플러스 유산균 아연 비타민D 30포 3개 120,000원 → 39,900원(66%) · 무료배송',
      url=NAVER+'2105125',
      image='https://g-selected.pstatic.net/MjAyNjExMThfMTM0/MDAxNzk0OTgyNDA1NjEz.mQLH1aqvzHntLQUqDfkFxfT0Pq8zuQEZZ6SF-x2SkaAg.HcR5gMbHyVHWBEc2aMJ4BiDPA-VUK88jTN9E2zk5Cxkg.JPEG/image.jpg?type=f320_480_q90'),
 dict(id='lv-20261223-2118934', date='2026-12-23', time='20:00', platform='네이버 쇼핑라이브',
      title='[조은나래x미스트롯] 연말 감사 특별 라이브+도라지청 최대 43% 특가', tag='전 제품 라이브 특가 할인',
      note='조은나래 국산 도라지청 스틱 600g 40포 70,000원 → 48,000원(31%) · 무료배송',
      url=NAVER+'2118934',
      image='https://g-selected.pstatic.net/MjAyNjEyMDJfMTAw/MDAxNzk2MTg0ODgzNDc1.AnylDCSd7LbGR6sKPT8v7sfKowVWMfSmkUmfBEPULOsg.i-DwhvRQmiNx84dgG9aRQMIyT7125kx1ulDs39GAEPog.PNG/image.png?type=f320_480_q90'),
 dict(id='lv-20261223-2131211', date='2026-12-23', time='20:30', platform='네이버 쇼핑라이브',
      title='[컬리x딸기]🍓입안 가득 달콤한 제철 딸기~50%할인', tag='✨ 제철 딸기 최대 50%할인',
      note='컬리N마트 · 제철딸기 특가 모아보기 · 가격 방송 중 공개',
      url=NAVER+'2131211',
      image='https://g-selected.pstatic.net/MjAyNjEyMTRfNDUg/MDAxNzk3MjMyNDg3NDk3.YcT_faS2XIv2_LW91y4Wq1zz5WtNXPtgD8kTMsr7O-gg.zu0Oa-kO4wMLL1iy_NlF3lxh63kS5U_c9GV5_NuX5Y0g.PNG/live_up1.png?type=f320_480_q90'),
 # 카카오 쇼핑라이브 · 12/22
 dict(id='lv-20261222-62653', date='2026-12-22', time='08:30', platform='카카오 쇼핑라이브',
      title='고디바 크레페 케이크 출시 고디바 100년의 달콤함', tag='고디바 5만원 금액권 증정',
      note='고디바 · [고디바] 다크 초콜릿 가나슈 크레페 케이크 + 케이크 픽 증정 · 혜택가 공개 예정',
      url='https://shoppinglive.kakao.com/live/62653',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261211103202_df715add02b7413e873ae1273da5d0ef.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261222-63079', date='2026-12-22', time='08:30', platform='카카오 쇼핑라이브',
      title='드시모네 장면역 특허유산균 17%+5%+7% 추가 할인', tag='드시모네 전 구매 요거트 증정',
      note='드시모네 · [BEST] 베이비 스텝1 6BOX(6개월분)+프라임 10일분+요거트 3팩&보냉백 증정 · 혜택가 공개 예정',
      url='https://shoppinglive.kakao.com/live/63079',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261216163843_b7a197fe194e4e49aab4d8a460f51707.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261222-62645', date='2026-12-22', time='10:00', platform='카카오 쇼핑라이브',
      title='베지밀&그린비아 주문 시 다이소 1만원 50명 추첨', tag='다이소 1만원 50명 추첨',
      note='베지밀 · [베지밀] 고단백 맛보기 190ml×16팩×3종(총 48팩) 외 모음전 · 혜택가 공개 예정',
      url='https://shoppinglive.kakao.com/live/62645',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261215170426_8afa36e0a5714e199bf01fdbcea86329.png%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261222-62630', date='2026-12-22', time='11:30', platform='카카오 쇼핑라이브',
      title='메리 젤리스마스! 카쇼라 겨울 메가 세일', tag='카쇼라특가/사은품+쿠폰+무배',
      note='젤리스푼 · 겨울 클리어런스 모음전(스누피·기모상하복·샤원피스·팬츠·레깅스·패딩·스키복 외) · 혜택가 공개 예정',
      url='https://shoppinglive.kakao.com/live/62630',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261211155135_64ebf7dd52894053b60e21b3658facd9.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261222-62803', date='2026-12-22', time='11:30', platform='카카오 쇼핑라이브',
      title='플레이조이 매직플레이 마법같은 클레이 놀이 시간', tag='최대 할인율 24%',
      note='플레이조이 · [퍼펙트 SET] 클레이 만들기 퍼니팩+버라이어티팩+클레이 · 혜택가 공개 예정 · 배송 4,000원',
      url='https://shoppinglive.kakao.com/live/62803',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261208110147_f31cb919dde943a0b358e24c355c6c67.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261222-63101', date='2026-12-22', time='17:00', platform='카카오 쇼핑라이브',
      title='홍익상회 봄내쭈꾸미 최대 50% 할인행사!', tag='톡채널친구추가 시 5% 할인',
      note='홍익상회 · 쫄깃탱글 봄내쭈꾸미 쭈꾸미볶음 300g×3팩 · 혜택가 공개 예정',
      url='https://shoppinglive.kakao.com/live/63101',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261216174522_26e22858d06a47589344dd8722877ce1.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
 dict(id='lv-20261222-61805', date='2026-12-22', time='19:00', platform='카카오 쇼핑라이브',
      title='뚜레쥬르 홀리데이 시즌 케이크 최대 25% OFF', tag='시즌 한정판/교환완료 이벤트',
      note='뚜레쥬르 · 홀리데이 스트로베리 퀸 · 혜택가 공개 예정',
      url='https://shoppinglive.kakao.com/live/61805',
      image='https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=https%3A%2F%2Ft1.kakaocdn.net%2Fshoppinglive%2Flive_page%2Fcontent%2Fcover_image%2Fportrait%2F20261211131906_76ec3601ec274463857378557cd404e2.jpg%3Ftype%3Dthumb%26opt%3DR1080x1500'),
]

have = {x['id'] for x in d['lives']}
for e in new_lives:
    if e['id'] in have:
        raise SystemExit('duplicate id ' + e['id'])
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda x: (x['date'], x['time']))
d['updatedAt'] = '2026-12-17T00:14:00+09:00'

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deals updated:', n, '| lives:', len(d['lives']), '(+%d)' % len(new_lives))
