import json, time, urllib.request, urllib.parse, datetime
KST=datetime.timezone(datetime.timedelta(hours=9))
BASE='https://apis.naver.com/selectiveweb/live_commerce_web'
HDR={'apigw-routing-key':'real-home-api','Accept':'application/json','Referer':'https://shoppinglive.naver.com/calendar','User-Agent':'Mozilla/5.0'}
def get(url):
    req=urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())
out={}
dates=[datetime.date(2026,12,d) for d in range(26,32)]+[datetime.date(2027,1,d) for d in range(1,4)]
for dt in dates:
    date=dt.isoformat()
    ts=int(datetime.datetime(dt.year,dt.month,dt.day,0,0,tzinfo=KST).timestamp()*1000)
    for cat in ['6','2']:
        items=[]; seen=set()
        url=f"{BASE}/v1/calendar/broadcast/timeline/current?categoryId=dc%3A{cat}&size=30&timestamp={ts}"
        data=get(url)
        def add(it):
            b=it.get('broadcast') or {}
            bid=b.get('id')
            if bid and bid not in seen:
                seen.add(bid); items.append(it)
        if data.get('currentBroadcast'): add(data['currentBroadcast'])
        for it in (data.get('prevBroadcasts') or {}).get('list') or []: add(it)
        nb=data.get('nextBroadcasts') or {}
        for it in nb.get('list') or []: add(it)
        cur=nb.get('next'); page=0
        while cur and page<20:
            url=f"{BASE}/v1/calendar/broadcast/timeline/next?categoryId=dc%3A{cat}&next={cur}&size=30"
            try: data=get(url)
            except Exception as e: print('ERR',date,cat,e); break
            lst=data.get('list') or []
            for it in lst: add(it)
            cur=data.get('next'); page+=1
            time.sleep(0.2)
        keep=[it for it in items if (it.get('broadcast') or {}).get('expectedStartDate','').startswith(date)]
        out[f'{date.replace("-","")}_dc:{cat}']=keep
        print(date, cat, 'total', len(items), 'on-date', len(keep), flush=True)
        time.sleep(0.2)
json.dump(out, open('/workspace/subak-hotdeal/work/20261226-0900/live/nv_timeline_1226_09.json','w'), ensure_ascii=False)
print('done')
