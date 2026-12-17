# -*- coding: utf-8 -*-
"""2026-12-17 11:2x 라이브 편성표만 갱신 (deals/weekend/gonggu 보존)."""
import json, datetime, shutil

SRC = '/workspace/subak-hotdeal/deals.json'
NOW = datetime.datetime.now().astimezone()
NOW_STR = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
STAMP = NOW.strftime('%Y-%m-%d %H:%M')

d = json.load(open(SRC, encoding='utf-8'))
shutil.copy(SRC, '/workspace/subak-hotdeal/work/20261217-1100/live/deals.backup.lives_1217.json')

lives = d['lives']
before = len(lives)

# 1) 이미 시작했거나 지난 방송 제거 (date+time <= now)
def started(x):
    dt = datetime.datetime.strptime(x['date'] + ' ' + x['time'], '%Y-%m-%d %H:%M')
    return dt <= NOW.replace(tzinfo=None)

removed = [x for x in lives if started(x)]
lives = [x for x in lives if not started(x)]

# 2) 새 방송 보충 (네이버 쇼핑라이브 캘린더 dc:6 키즈 / dc:2 푸드, API timeline 2026-12-17~12-23)
new_items = [
    {
        "id": "lv-20261217-2089862", "date": "2026-12-17", "time": "15:30",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍]🏆대상수상🏆 홍삼이 이렇게 맛있다고? 홍삼그래놀라 특가",
        "tag": "🏆K-인삼 어워즈 대상수상",
        "note": "샌미언니 · 케이부스트 홍삼 그래놀라 오리지널 1개입 25,000원(37% 할인) · K-인삼 어워즈 대상수상",
        "url": "https://shoppinglive.naver.com/livebridge/2089862",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDdfMjkx/MDAxNzk2NjEwMjEyNzMw.Pao_gAA7zRFCoME1u_SrtxoY4SXgOmPb4D6SJ4v5k5og.MG2uCcEtDunsHPIfZih3NLHxDfn6029CxoFaf8zHFhEg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261217-2108846", "date": "2026-12-17", "time": "19:00",
        "platform": "네이버 쇼핑라이브",
        "title": "레고® 크리스마스 - 어덜트 선물 추천",
        "tag": "한정 사은품 증정",
        "note": "레고 공식스토어 · 레고 스페셜 40820 대형 산타 미니피겨 [공식] 64,700원(20% 할인)",
        "url": "https://shoppinglive.naver.com/livebridge/2108846",
        "image": "https://g-selected.pstatic.net/MjAyNjExMjNfMjI4/MDAxNzk1Mzk3NDU1ODE0.VSS4JyEBEa8g16d9FcRYrHdW7YH3q5HfTVGLoLDN-2gg.-MTBUCKUuBt8sJ2O9awdLCqoqcWJUGothb8jSVKi5sIg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261217-2107839", "date": "2026-12-17", "time": "19:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[앵콜] 홀리데이+세일 특집🔥영양젤리 오메가3 할인+적립",
        "tag": "홀리데이+세일 특가🔥",
        "note": "아주헬스케어 · 올키X헬로카봇 비타젤리 열대과일맛 3박스 외 2종(총 45포) 39,500원(22% 할인) · 성장기 어린이 아연·비타민 젤리",
        "url": "https://shoppinglive.naver.com/livebridge/2107839",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDlfMjQ5/MDAxNzk2Nzk4MTA5MDgx.tpk6Oe9YDK2ZpWcTpQA8XRtqPd2t_bUbAXymxhrkwkcg.MEJMbnqZSODWDnD6jYyngUXE2hZJl0eQ8XJ5ZGuCn-cg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261217-2093576", "date": "2026-12-17", "time": "21:00",
        "platform": "네이버 쇼핑라이브",
        "title": "이롬 NEW 99고칼슘두유! 최대 47%할인+적립+막퍼주는 증정 혜택!",
        "tag": "최대 47% 할인+적립",
        "note": "just do EAT · 이롬 황성주박사의 99고칼슘 국산콩두유 190ml 16개 11,000원(41% 할인)",
        "url": "https://shoppinglive.naver.com/livebridge/2093576",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTBfMjg4/MDAxNzk2ODk1NDY3NTA5.MH_4y6BsPCg10m0fnCbYmTpca0fy2Yo_ztBzf1N6j_cg.pyDdCFcI76MTAln3mauaxeslyS1pVZm_fvwqBDUOwwgg.PNG/live_up1.png?type=w600_q90",
    },
    {
        "id": "lv-20261221-2123500", "date": "2026-12-21", "time": "10:00",
        "platform": "네이버 쇼핑라이브",
        "title": "✨[런칭 특집] 조르단 고불소 치약 런칭 라이브✨",
        "tag": "딱 1시간특가+슈퍼적립",
        "note": "동아제약 생활 공식스토어 · 조르단 고불소 믹스베리향 치약 75g 3개 23,700원 · 치약 본품 증정",
        "url": "https://shoppinglive.naver.com/livebridge/2123500",
        "image": "https://g-selected.pstatic.net/MjAyNjA5MDFfOTcg/MDAxNzg4MjM3Njk5NDc1.Sv_PUfh4aiWM70xeAlP_FnNpwe5TfESVS3EX7uXblP8g.GyOuQGROEfEzHRj0uTSC7TYlkf6zYv3dPtjJZ-wOy3og.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261222-2127745", "date": "2026-12-22", "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[간딱!] LA갈비 불고기 제육 세트 / 홀리데이 라스트세일 / 무료배송",
        "tag": "품절대란 당일생산 인기템",
        "note": "간딱 · 양념 LA갈비 꽃갈비 손님상 세트 800g×2팩(6인분) 57,900원(22% 할인) · 무료배송",
        "url": "https://shoppinglive.naver.com/livebridge/2127745",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTBfNjUg/MDAxNzk2ODk1Njk0NzMy.QLV8EC6Z-L1MLIKQ92BcxyqdIRnXhyHMJsOqbbs_95Ig.gPK-AUGde6nou_whaX4lsIrThvBbusmYzl5vvZsM9WYg.JPEG/image.jpg?type=w600_q90",
    },
]
urls = {x['url'] for x in lives}
for it in new_items:
    assert it['url'] not in urls, it['url']
    urls.add(it['url'])
    lives.append(it)

lives.sort(key=lambda x: (x['date'], x['time'], x['id']))
d['lives'] = lives
d['updatedAt'] = NOW_STR

json.dump(d, open(SRC, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('now', STAMP, 'before', before, 'after', len(lives))
print('removed', len(removed))
for x in removed:
    print('  -', x['date'], x['time'], x['platform'], x['title'][:40])
print('dup urls', len(lives) - len({x['url'] for x in lives}))
print('dup ids', len(lives) - len({x['id'] for x in lives}))
print('first future', lives[0]['date'], lives[0]['time'], lives[0]['title'][:30])
