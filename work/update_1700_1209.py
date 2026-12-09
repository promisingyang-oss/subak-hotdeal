import json

P = 'deals.json'
d = json.load(open(P, encoding='utf-8'))

NOW = '2026-12-09'

# id: (hh:mm, short note, condition override or None, field patches dict, text replacements list)
updates = {
 'new-20261201-07': ('17:05', '21,000원·39% → 12,900원·후기 20(5.0)', None, {}, []),
 'new-20261201-08': ('17:05', '21,000원·39% → 12,900원·후기 47(4.8)', None, {}, []),
 'new-20261202-08': ('17:05', '49,800원·49% → 25,420원·리뷰 1·배송 3,000원(6만↑ 무료)', None, {}, []),
 'new-20261203-01': ('17:05', '29,900원·54% → 13,500원·리뷰 73(4.7)·12/11(금) 92%', None, {}, []),
 'new-20261203-07': ('17:05', '115,000원·52% → 55,200원·후기 6(4.8)', None, {}, []),
 'new-20261204-02': ('17:06', '15,000원·27% → 10,900원·무료배송·12/11(금) 이내', None, {}, []),
 'new-20261129-02': ('17:06', '79,800원·47% → 41,800원·리뷰 4,846·12/11(금) 86%', None, {}, []),
 'new-20261129-29': ('17:06', '19,900원·40% → 11,900원·리뷰 1,689·12/11(금) 83%', None, {}, []),
 'new-20261129-30': ('17:06', '68,000원·36% → 43,500원·리뷰 1,201·12/11(금) 95%', None, {}, []),
 'new-20261129-32': ('17:06', '14,500원·12% → 12,760원·무료배송(CJ)·12/11(금) 97%', None, {}, []),
 'new-20261129-37': ('17:06', '33,000원·13% → 28,500원·리뷰 27·누적구매 818', None, {}, []),
 'new-20261201-01': ('17:06', '20,900원·14% → 17,900원(종전 20,810원·17,820원에서 80원 인상)·상품평 0·12/11(금) 89%',
                     None,
                     {'price': 17900, 'was': 20900, 'disc': 14, 'unitValue': 13},
                     [('17,820원', '17,900원'), ('20,810', '20,900')]),
 'new-20261201-09': ('17:07', '32,900원·49% → 16,490원·무료배송·12/11(금) 이내', None, {}, []),
 'new-20261201-10': ('17:07', '45,000원·46% → 23,900원·무료배송·12/11(금) 이내', None, {}, []),
 'new-20261201-14': ('17:07', '26,500원·20% → 21,200원·무료배송(한진)·12/12(토) 91%(12/11 56%)',
                     '쿠폰가 · 무료배송(한진) · 12/12(토)까지 도착 91%(12/11 56%)', {}, [('도착 88%', '도착 91%')]),
 'new-20261201-19': ('17:07', '25,800원·5% → 24,510원·무료배송(CJ)', None, {}, []),
 'new-20261129-05': ('17:07', '125,000원·12% → 108,900원·무료배송·12/11(금) 이내', None, {}, []),
 'new-20261129-06': ('17:07', '6,500원·20% → 5,200원·리뷰 35·배송 3,000원(3만↑ 무료)·12/11(금) 99%', None, {}, []),
 'new-20261129-18': ('17:07', '109,000원·24% → 82,000원·리뷰 5,091·무료배송·12/11(금) 93%', None, {}, []),
 'new-20261129-19': ('17:07', '49,000원·49% → 24,900원·무료배송·12/11(금) 93%', None, {}, []),
 'new-20261129-20': ('17:08', '27,900원·21% → 21,900원·무료배송·제주 배송 불가·12/11(금) 88%', None, {}, []),
 'new-20261201-20': ('17:08', '17,600원·20% → 14,080원·배송 3,000원(3만↑ 무료)·내일(목) 출발', None, {}, []),
 'new-20261205-02': ('17:08', '34,900원·53% → 16,400원·리뷰 174·무료배송·12/11(금) 99%', None, {}, []),
 'new-20261207-03': ('17:08', '29,900원·72% → 8,420원·후기 4(5.0)', None, {}, []),
 'ohou-new-06': ('17:08', '12,800원·7% → 11,800원·리뷰 19·무료배송·12/14(월) 99%', None, {}, []),
 'ohou-new-07': ('17:08', '79,200원·57% → 33,900원·리뷰 289·무료배송·12/11(금) 94%', None, {}, []),
 'new-20261129-12': ('17:08', '15,600원·16% → 12,950원·무료배송·12/14(월) 출발·12/16(수) 98%',
                     None, {'disc': 16}, []),
}

n = 0
seen = set()
for x in d['deals']:
    if x['id'] in updates:
        t, note, cond, patch, reps = updates[x['id']]
        x['checked'] = '%s %s' % (NOW, t)
        x['sourceNote'] = x.get('sourceNote', '').rstrip() + ' · %s %s 재확인(%s)' % (NOW, t, note)
        if cond:
            x['condition'] = cond
        x.update(patch)
        for a, b in reps:
            x['condition'] = x['condition'].replace(a, b)
        n += 1
        seen.add(x['id'])
print('deals updated:', n, 'missing:', set(updates) - seen)

# ---- lives: remove started, add new ----
before = len(d['lives'])
removed = []
keep = []
for l in d['lives']:
    if l['date'] == '2026-12-09' and l['time'] == '17:00' and (
            '2120982' in l['url'] or 'live/62437' in l['url']):
        removed.append((l['time'], l['platform'], l['title']))
    else:
        keep.append(l)
d['lives'] = keep

new_lives = [
 {
  'id': 'lv-20261210-301',
  'date': '2026-12-10',
  'time': '10:00',
  'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] 클룹x홀리데이+세일 올해 마지막 라이브 ~75%',
  'tag': '애사비소다 제로 탄산음료 59% · 무료배송 · 라이브 경품',
  'note': '클룹 애사비소다 제로 탄산음료 콜라/사이다 500ml 12개+10종 12개 골라담기+화이바 2개 67,200→27,400원(59%)·무료배송 · 알림받기 쿠폰 · 소통왕·구매인증 이벤트 각 10명 증정',
  'url': 'https://shoppinglive.naver.com/livebridge/2085931',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMTBfMTMg/MDAxNzk0MjgyNzc4NDc4.e1cshzMCzRp04unwHDawXsJx8oa1Hx37EOJMA5qa1Fsg._Bx3Ay4cArDMu_sQO1lwFtUvLgKk3H1bUBo1ULIMsbEg.PNG/image.png?type=w600_q90',
 },
 {
  'id': 'lv-20261211-301',
  'date': '2026-12-11',
  'time': '19:00',
  'platform': '네이버 쇼핑라이브',
  'title': '[폴레드데이] 폴레드 카시트 연말결산 최대 혜택! 폴레드데이 한정 구성!',
  'tag': '폴레드 카시트 연말결산 · 라이브 한정 구성',
  'note': '폴레드(POLED) 카시트 연말결산 라이브 · 12월 11일 오후 7시 라이브 시작(방송 페이지)',
  'url': 'https://shoppinglive.naver.com/livebridge/2090526',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDJfNDQg/MDAxNzk2MTk2NzkzOTg0.8a7DTuCa1mpBgfdDOED4kensZIbVLHn6jZi2y_44Sgog.5SY6kwveHMBr80c9lKBwmkJfh3re82GeR6VT2b1Jb6og.JPEG/image.jpg?type=w600_q90',
 },
 {
  'id': 'lv-20261214-301',
  'date': '2026-12-14',
  'time': '11:00',
  'platform': '네이버 쇼핑라이브',
  'title': '크림하우스📏원하는 공간에 한장으로! 맞춤폴더매트',
  'tag': '맞춤폴더매트 4cm · 라이브 3% 쿠폰',
  'note': '크림하우스 맞춤폴더매트 라이브(원하는 공간에 한 장으로) · 12월 14일 오전 11시 라이브 시작(방송 페이지)',
  'url': 'https://shoppinglive.naver.com/livebridge/2124618',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDhfMjkw/MDAxNzk2NzA4NjU3MDM2.ZVYPlu93VYtb-gI4uol3W9p5iXPcQJhlzmNWbc9tBsAg.5SNjHLMf2YcSyGQB4XepV_DUcScD5MqqTmgtDFMROJAg.JPEG/image.jpg?type=w600_q90',
 },
 {
  'id': 'lv-20261215-301',
  'date': '2026-12-15',
  'time': '11:00',
  'platform': '네이버 쇼핑라이브',
  'title': '[몰리멜리프렌즈] 2026 연말결산 특가 LIVE!',
  'tag': '키즈 의류 연말결산 · 장바구니 할인',
  'note': '몰리멜리프렌즈 2026 연말결산 특가 라이브(키즈 의류) · 12월 15일 오전 11시 라이브 시작(방송 페이지)',
  'url': 'https://shoppinglive.naver.com/livebridge/2088796',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDlfMTAg/MDAxNzk2Nzk3MDQ1OTcx.12-2g2Fyg4_18ybX1FTNokg90_Gl5BPNOuDZe_K_x_Ug.H7Nzb_Pju_hHpDYYh6qF8UHl06GYXm1l8KPAhgJne3sg.JPEG/image.jpg?type=w600_q90',
 },
]

# insert in date/time order
def key(l):
    return (l['date'], l['time'])

for nl in new_lives:
    idx = len(d['lives'])
    for i, l in enumerate(d['lives']):
        if key(l) > key(nl):
            idx = i
            break
    d['lives'].insert(idx, nl)

print('lives before', before, 'removed', removed, 'after', len(d['lives']))
ids = [l['id'] for l in d['lives']]
print('dup ids:', len(ids) - len(set(ids)))
deals_ids = [x['id'] for x in d['deals']]
print('deal dup ids:', len(deals_ids) - len(set(deals_ids)), 'deals', len(deals_ids))

d['updatedAt'] = '2026-12-09T17:12:00+09:00'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved')
