# 2026-12-15 16:00 순환 갱신 반영 스크립트 (기록용)
# - 비쿠팡 순환 34건(오늘의집 22 · G마켓 8 · 무신사 4) checked -> 2026-12-15 16:08
# - 쿠팡은 504로 중단하여 checked 미변경
# - 라이브 신규 5건 추가, 제거 0건
import json, datetime
p='deals.json'
d=json.load(open(p))
now=datetime.datetime.now()
checked=now.strftime('%Y-%m-%d %H:%M')
for x in d['deals']:
    if x.get('checked')=='2026-12-15 14:22' and x['source']!='쿠팡':
        x['checked']=checked
new_lives=[json.loads(l) for l in open('work/lives_20261215_16.json', encoding='utf-8')]
have={l['id'] for l in d['lives']}
for nl in new_lives:
    if nl['id'] not in have:
        d['lives'].append(nl)
d['lives'].sort(key=lambda l:(l['date'],l['time']))
d['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:%S+09:00')
json.dump(d, open(p,'w'), ensure_ascii=False, indent=1)
