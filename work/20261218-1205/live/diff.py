import json,re,datetime
from collections import Counter
KST=datetime.timezone(datetime.timedelta(hours=9))
now=datetime.datetime(2026,12,18,12,10,tzinfo=KST)
d=json.load(open('../../../deals.json'))
lives=d['lives']
print('lives',len(lives), Counter(l['date'] for l in lives))
have_ids=set()
for l in lives:
    m=re.search(r'livebridge/(\d+)',l['url']) or re.search(r'/live/(\d+)',l['url'])
    if m: have_ids.add(m.group(1))
print('have ids',len(have_ids))

print('=== NAVER not registered (12/18~12/24) ===')
nv=json.load(open('nv_timeline_1205.json'))
for k,v in sorted(nv.items()):
    for it in v:
        b=it.get('broadcast') or {}
        bid=str(b.get('id'))
        esd=b.get('expectedStartDate')
        if not esd: continue
        dt=datetime.datetime.fromisoformat(esd).replace(tzinfo=KST)
        if dt.date()<datetime.date(2026,12,18): continue
        if bid in have_ids: continue
        prods=[]
        for p in (it.get('broadcasts') or []):
            nm=p.get('name') or p.get('title')
            if nm: prods.append(nm)
        prods=list(dict.fromkeys(prods))
        print(dt.strftime('%m/%d %H:%M'),'dc',k.split('dc:')[1],bid,'|',(b.get('title') or '')[:60],'| prods:',', '.join(prods)[:150])
