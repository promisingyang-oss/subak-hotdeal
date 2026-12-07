#!/usr/bin/env python3
# 2026-12-07 12:00 정기 갱신: 확인 29건(쿠팡 6 + 오늘의집 16 + G마켓 2 + 29CM 5), 라이브 정리/보충
import json, shutil, datetime

P = 'deals.json'
shutil.copy(P, 'work/deals.backup.1200.json')
d = json.load(open(P))

STAMP = '2026-12-07 12:15'
UPD = '2026-12-07T12:15:00+09:00'

# id -> 확인 메모(가격·할인율·정가 유지 확인)
conf = {
 # 쿠팡 (성공 6건)
 'new-20261202-03': '11,900원·48% 유지(22,900원·상품평 363·12/8 도착)',
 'new-20261202-05': '19,900원·44% 유지(35,800원·상품평 749·1매당 14원·무료배송)',
 'new-20261202-02': '25,900원·26% 유지(35,000원·상품평 1,468)',
 'new-20261130-10': '23,820원·41% 유지(40,900원·상품평 2,827)',
 'new-20261130-15': '15,150원·41% 유지(26,000원·상품평 1,973·10g당 631원)',
 'new-20261130-04': '8,130원·80% 유지(41,900원·상품평 75,032)',
 # 오늘의집
 'new-20261204-01': '67,500원·24% 유지(89,700원·12/9 이내 90%)',
 'new-20261207-1': '53,900원·21% 유지(69,000원·리뷰 926)',
 'new-20261130-12': '47,900원·36% 유지(76,000원)',
 'new-20261129-30': '43,500원·36% 유지(68,000원·리뷰 1,190)',
 'new-20261129-28': '12,900원·35% 유지(20,000원·리뷰 9,664)',
 'new-20261201-10': '23,900원·46% 유지(45,000원)',
 'new-20261129-20': '21,900원·21% 유지(27,900원)',
 'new-20261129-19': '24,900원·49% 유지(49,000원)',
 'new-20261129-06': '5,200원·20% 유지(6,500원·배송 3,000원)',
 'new-20261129-05': '108,900원·12% 유지(125,000원)',
 'new-20261129-02': '41,800원·47% 유지(79,800원·리뷰 4,803)',
 'ohou-new-04': '36,700원·52% 유지(77,960원·리뷰 20,145)',
 'ohou-new-01': '123,440원·29% 유지(174,000원)',
 'meokkaebi-01': '25,900원·37% 유지(41,160원)',
 'new-20261205-01': '8,900원·69% 유지(28,800원·리뷰 11,943)',
 'new-20261205-03': '11,200원·62% 유지(29,900원·리뷰 5,478)',
 # G마켓
 'new-20261129-12': '13,380원·19% 유지(16,600원)',
 'new-20261130-19': '16,900원·34% 유지(25,800원·무료배송)',
 # 29CM
 'new-20261202-08': '25,420원·49% 유지(49,800원)',
 'cm29-07': '42,900원·16% 유지(50,900원)',
 'cm29-06': '19,800원·17% 유지(23,900원)',
 'cm29-10': '23,800원 유지(정가 표기 없음)',
 'cm29-02': '26,900원·18% 유지(32,900원)',
}

ids = [x['id'] for x in d['deals']]
assert len(ids) == len(set(ids)), 'duplicate ids'
n = 0
for x in d['deals']:
    if x['id'] in conf:
        memo = ' · %s 재확인(%s)' % (STAMP, conf[x['id']])
        x['sourceNote'] = (x.get('sourceNote') or '').rstrip() + memo
        x['checked'] = STAMP
        n += 1
print('deals checked updated:', n, '/', len(conf))

# ---------------- 라이브 편성표 ----------------
before = len(d['lives'])
remove = {'lv-20261207-94', 'lv-20261207-93'}   # 11:30 캐치X꿀빵이네, 12:00 하루의온도X니도 (시작)
d['lives'] = [x for x in d['lives'] if x['id'] not in remove]
print('lives removed:', before - len(d['lives']))

new_lives = [
 {'id': 'lv-20261207-109', 'date': '2026-12-07', 'time': '19:00', 'platform': '네이버 쇼핑라이브',
  'title': '일화 12월 브랜드딜 앵콜라이브', 'tag': '앵콜 라이브 · 최대 29% 할인',
  'note': '라만시 350ml×24개 24,900원 → 17,500원(29%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2109305',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMjNfMTc1/MDAxNzk1NDEzMTM4Nzgz.XOkhMKkNv-9ke6Ox4__y31deq2HeTtEa5uyyhgOsGoUg.o9dnA0Ru5Gk6bU7tMXIYMz_VAStfJt9vqghhUV27Uwwg.PNG/image.png?type=f320_480_q90'},
 {'id': 'lv-20261207-110', 'date': '2026-12-07', 'time': '19:00', 'platform': '네이버 쇼핑라이브',
  'title': '제스프리 키위로 달콤하고 설레는 크리스마스 준비🎄', 'tag': '제스프리 키위 특대과 · 22% 할인',
  'note': '제스프리 키위 특대과 1.2kg(9개) 29,900원 → 23,300원(22%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2119866',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDNfMTIw/MDAxNzk2MjYxMTEyNzE1.54WVctdobclam9k627berPRqbvaXhjvdi2_BbE67GHog.d0xLEw3XhbeAufB0zeIRUyb0NSsZB3FL5h0U7_hVwlYg.JPEG/image.jpg?type=f320_480_q90'},
 {'id': 'lv-20261210-14', 'date': '2026-12-10', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '아기띠의 새로운 기준, 다이얼핏 MAX & PRO 12월 쇼핑 LIVE', 'tag': '오직 라이브에서만 즉시할인 10,000원',
  'note': '허그파파 다이얼핏 MAX 아기띠 519,000원 → 489,000원(5%) · 배송비 3,500원',
  'url': 'https://shoppinglive.naver.com/livebridge/2115160',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDRfMTQ1/MDAxNzk2MzUyMTgzNTk2.NbvKLS-KLzDomp5Z8tnHDWe2UKs3z81o25YOXRitJi8g.gexz2UlBz9I0dv4_7eZ3niwjb_bCpbvi41-Vo38bsogg.JPEG/image.jpg?type=f320_480_q90'},
 {'id': 'lv-20261210-15', 'date': '2026-12-10', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '아듀 2026! 다이치 올해 마지막 네이버 라이브', 'tag': '연말 마지막 라이브 · 27% 할인',
  'note': '다이치 원픽스 360 플러스 아이사이즈 회전형 카시트 ISOFIX 990,000원 → 718,000원(27%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2121826',
  'image': 'https://g-selected.pstatic.net/MjAyNjEyMDRfOTUg/MDAxNzk2MzcxOTkwNjcz.Xodcnp0D4DhMVb5RdkZ1yCMN2p2nZtOQqh-v_esM3JQg.Ju4xWHY0RSjwD8JhNh7dMIdNjWa8xSZXdDkF0p5Lvegg.PNG/image.png?type=f320_480_q90'},
 {'id': 'lv-20261211-12', 'date': '2026-12-11', 'time': '11:00', 'platform': '네이버 쇼핑라이브',
  'title': '[블루밍] [립프로그x홀리데이+세일] 크리스마스 선물 준비 시작!', 'tag': '립프로그 역할놀이 장난감 · 41% 할인',
  'note': '립프로그 아이스크림 카트 디럭스(민트초코) 168,000원 → 97,800원(41%) · 무료배송',
  'url': 'https://shoppinglive.naver.com/livebridge/2089970',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMjdfMTA5/MDAxNzk1NzQ3Njg3MjY1.bL3MK26SMQjGaa8VeZKI1173gsf-qy2_YIvzdELCftwg.nVZsSQVfnb42xOxQUvgxW0SXmUMkYm-BrKeI4PWijUEg.JPEG/image.jpg?type=f320_480_q90'},
]
existing_ids = {x['id'] for x in d['lives']}
for L in new_lives:
    assert L['id'] not in existing_ids, L['id']
d['lives'].extend(new_lives)
d['lives'].sort(key=lambda x: (x['date'], x['time']))

d['updatedAt'] = UPD
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)

print('lives after:', len(d['lives']))
print('deals:', len(d['deals']), 'unique ids:', len({x['id'] for x in d['deals']}))
print('12/7 lives:', [(x['time'], x['title'][:20]) for x in d['lives'] if x['date'] == '2026-12-07'])
