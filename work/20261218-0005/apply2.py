import json, datetime
from collections import Counter
P = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(P, encoding='utf-8'))
NOW = datetime.datetime(2026, 12, 18, 0, 15)
# 1) 시작 지난 라이브 제거
before = len(d['lives'])
d['lives'] = [l for l in d['lives']
              if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time']) > NOW]
print('removed', before - len(d['lives']))

new = {
 "id": "lv-20261225-2128765", "date": "2026-12-25", "time": "18:00",
 "platform": "네이버 쇼핑라이브",
 "title": "겨울 신상 칸쵸호빵",
 "tag": "",
 "note": "네이버Show핑라이브 · [12입] 칸쵸호빵 4입(단팥·야채·초코) 16,900원 → 12,900원(23%) · 겨울간식 기획전 22종 · 무료배송 · 12/18 00:15 네이버 캘린더 확인",
 "url": "https://shoppinglive.naver.com/livebridge/2128765",
 "image": "https://g-selected.pstatic.net/MjAyNjEyMTFfMTg4/MDAxNzk2OTcyNzEyNjQ4.0YXkf1yh4r0oYxh4jNYRC99zDB_dhD66u-IYC5wKyGog._mOlZUjON4Ht3R3_IYLMZboXkKKjxXXEFLnUGY3kSUMg.PNG/image.png?type=w600_q90",
}
have = {l['url'] for l in d['lives']}
if new['url'] in have:
    print('dup, skip')
else:
    d['lives'].append(new)
    print('added', new['id'])
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = '2026-12-18T00:15:00+09:00'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lives', len(d['lives']), Counter(l['date'] for l in d['lives']))
print('deals', len(d['deals']), Counter(x['checked'] for x in d['deals']))
