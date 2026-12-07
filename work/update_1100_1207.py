#!/usr/bin/env python3
# 2026-12-07 11:00 정기 순환 업데이트
# - 08:06 잔여 5건 + 09:05 27건 = 32건 실제 페이지 확인(전부 가격 유지)
# - 쿠팡 39건 중 1건(new-20261202-09)만 접근 성공 → 인상 반영, 나머지 38건 checked 유지
# - 라이브: 12/7 11:00 시작 3건 제거, 12/8 네이버 푸드 5건 보충
import json, shutil, datetime, subprocess

PATH = 'deals.json'
STAMP = subprocess.check_output(['bash', '-lc', "TZ=Asia/Seoul date '+%Y-%m-%d %H:%M'"]).decode().strip()
TS = STAMP  # 예: 2026-12-07 11:17
iso = STAMP.replace(' ', 'T') + ':00+09:00'

shutil.copy(PATH, 'work/deals.backup.1100.json')

d = json.load(open(PATH, encoding='utf-8'))

checked_keep = {
    'new-20261130-07': '23,460원·31%',
    'new-20261201-07': '12,900원·39%',
    'new-20261201-08': '12,900원·39%',
    'new-20261203-03': '28,320원·52%',
    'new-20261129-37': '28,500원·13%',
    'new-20261206-01': '12,300원·75%',
    'new-20261203-01': '13,500원·54%',
    'new-20261130-11': '28,900원·32%',
    'new-20261204-02': '10,900원·27%',
    'new-20261129-29': '11,900원·40%',
    'new-20261129-18': '82,000원·24%',
    'new-20261129-32': '12,760원·12%',
    'new-20261201-19': '24,510원·5%',
    'ohou-new-13': '13,000원·19%',
    'ohou-new-12': '11,900원·27%',
    'new-20261201-20': '14,080원·20%',
    'ohou-new-10': '13,230원·44%',
    'ohou-new-09': '17,000원·39%',
    'new-20261201-14': '21,200원·20%',
    'ohou-new-07': '33,900원·57%',
    'ohou-new-06': '11,800원·7%',
    'ohou-new-05': '63,000원·35%',
    'new-20261201-14b': '',
    'ohou-new-03': '24,900원·34%',
    'ohou-new-02': '19,500원·42%',
    'gmarket-new-01': '16,630원·40%',
    'meokkaebi-06': '17,900원·19%',
    'meokkaebi-05': '19,900원·54%',
    'meokkaebi-03': '17,900원·30%',
    'meokkaebi-02': '19,390원·30%',
    'new-20261201-01': '17,900원',
    'new-20261201-09': '16,490원·49%',
    'new-20261205-02': '16,400원·53%',
}
checked_keep.pop('new-20261201-14b', None)

n = 0
for x in d['deals']:
    if x['id'] in checked_keep:
        x['sourceNote'] = x['sourceNote'].rstrip(' ·') + f" · {TS} 재확인({checked_keep[x['id']]} 유지)"
        x['checked'] = TS
        n += 1

# 쿠팡 1건: 인상 확인 (13,880/48% → 15,430/42%)
for x in d['deals']:
    if x['id'] == 'new-20261202-09':
        x['price'] = 15430
        x['disc'] = 42
        x['unitValue'] = 309
        x['sourceNote'] = x['sourceNote'].rstrip(' ·') + f" · {TS} 재확인(26,800원 → **15,430원·42%**로 인상(100g당 309원), 정가 26,800원 유지, 쿠팡 접근 재개 시점 확인)"
        x['checked'] = TS
        n += 1

# 라이브: 11:00 시작 3건 제거
drop = {'lv-20261207-39', 'lv-20261207-38', 'lv-20261207-92'}
d['lives'] = [l for l in d['lives'] if l['id'] not in drop]

add = [
    dict(id='lv-20261208-110', date='2026-12-08', time='10:00', platform='네이버 쇼핑라이브',
         title='슈퍼단골과 함께하는 즉떡&분식 라이브! 재구매 할 때마다 추가 적립!',
         tag='홍단 떡볶이 밀키트 3,900원',
         note='홍단 떡볶이 밀키트 2인분(쌀떡·밀떡 즉석) 5,500원 → 3,900원(29%) · 배송비 4,000원 · 재구매 적립',
         url='https://shoppinglive.naver.com/livebridge/2104482',
         image='https://g-selected.pstatic.net/MjAyNjExMjZfMjc5/MDAxNzk1NjU0Nzg4NzM2.RPEiuhF-bVGdeG2e0uPPg3r_6lAdqWP4J4fWt-lf0aUg.Ndfud4DIyz13YA3374EBFNm3E66CXDU_msLTDXfpROEg.PNG/live_up1.png?type=f320_480_q90'),
    dict(id='lv-20261208-111', date='2026-12-08', time='10:00', platform='네이버 쇼핑라이브',
         title='[오늘의윤미담X쌀명당] 쌀 유목민들의 마침표♥️ 26년 햅쌀 특가',
         tag='26년 햅쌀 고시히카리',
         note='쌀명당 씻어나온쌀 고시히카리 1kg 14,000원 → 8,900원(36%) · 배송비 3,000원',
         url='https://shoppinglive.naver.com/livebridge/2113071',
         image='https://g-selected.pstatic.net/MjAyNjEyMDFfODkg/MDAxNzk2MTAyNDYzODQ0.OzHTk6T-upH6EgGxvG_35peQ8rHDBP2SQY_QWyL2qDcg.EX7k7epyz_a_UXHpn8ZzDH9hZwxLjd5-Go8bpXjJCoYg.PNG/image.png?type=f320_480_q90'),
    dict(id='lv-20261208-112', date='2026-12-08', time='10:30', platform='네이버 쇼핑라이브',
         title='[블루밍]전복죽 1팩 8,190원🦪 완도산 활전복 내장',
         tag='완도 활전복내장죽 220g',
         note='프리미엄 완도 활전복내장죽 220g 3개 38,900원 → 29,900원(23%) · 무료배송 · 구매인증 추첨',
         url='https://shoppinglive.naver.com/livebridge/2096155',
         image='https://g-selected.pstatic.net/MjAyNjA3MTRfMjEz/MDAxNzg0MDA0NzI5NjUx.bLYOISJSwVmD3PzzL8m62FCljUMT5t8sgYKjgKniQAQg.AUJzt82-BOJZ2Cmcg8ESsuwjYEwpseqHh9ec2x48iZ0g.JPEG/image.jpg?type=f320_480_q90'),
    dict(id='lv-20261208-113', date='2026-12-08', time='11:00', platform='네이버 쇼핑라이브',
         title='[블루밍데이즈]🎉한우이츠로 준비하는 홈파티 한우🎉',
         tag='마장동 투뿔 한우 최대 86%',
         note='마장동 구이용 투뿔 한우 골라담기 129,000원 → 16,900원(86%) · 배송비 3,500원',
         url='https://shoppinglive.naver.com/livebridge/2091448',
         image='https://g-selected.pstatic.net/MjAyNjExMTBfMjE1/MDAxNzk0Mjk4MzA5Nzkw._9tpKnnoaNQmnp7ZXCIdxvo1RNrFDpiycdgXDgyvnzYg.9rAcZVXA6bSF4ars58Es2dkkVcoFp8CjDw5Fa-YSXHIg.PNG/image.png?type=f320_480_q90'),
    dict(id='lv-20261208-114', date='2026-12-08', time='11:00', platform='네이버 쇼핑라이브',
         title='한정판 프링글스 클리커&Npay3천원까지❤️ 켈로그 슈퍼끝딜⚡',
         tag='프링글스 10개 골라담기',
         note='프링글스 오리지널 110g 5개+스위트어니언 외 5개 골라담기 38,000원 → 19,800원(47%) · 무료배송',
         url='https://shoppinglive.naver.com/livebridge/2095452',
         image='https://g-selected.pstatic.net/MjAyNjEyMDdfNDUg/MDAxNzk2NjAyMjMzMDUw.Xuyj2bF0do5rDD_tlePQYseze8TZmKrK8Lm9vajOFvYg.tqpYn1u7a4U_rdTUCENdHRsZsCi_cVq9vcuTzknzHN4g.PNG/image.png?type=f320_480_q90'),
]
d['lives'].extend(add)
d['lives'].sort(key=lambda z: (z['date'], z['time']))

d['updatedAt'] = iso

json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

ids = [x['id'] for x in d['deals']]
print('deals', len(d['deals']), 'dup', len(ids) - len(set(ids)))
print('lives', len(d['lives']), 'live dup', len(d['lives']) - len({l['id'] for l in d['lives']}))
print('checked updated', n, 'updatedAt', d['updatedAt'])
print('11시 이후 12/7 라이브:', [ (l['time'], l['title'][:20]) for l in d['lives'] if l['date']=='2026-12-07'])
