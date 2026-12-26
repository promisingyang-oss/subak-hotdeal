import json, urllib.request, time, datetime
HDR={'Accept':'application/json','Referer':'https://shoppinglive.kakao.com/calendar','User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'}
def get(url):
    req=urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())
out={}
dates=['202612%02d'%d for d in range(26,32)]+['20270101','20270102','20270103']
for ds in dates:
    for tab in ['CATEGORY-2','CATEGORY-7','ALL']:
        url=f"https://shoppinglive.kakao.com/api/v2/live-calendar?tabId={tab}&displayFrom={ds}&displayTo={ds}&size=200"
        try:
            data=get(url)
        except Exception as e:
            print('ERR',ds,tab,e); continue
        out[f"{ds}_{tab}"]=data
        print(ds,tab,len(data.get('contents') or []),flush=True)
        time.sleep(0.3)
json.dump(out,open('/workspace/subak-hotdeal/work/20261226-1000/live/kk_cal_1226_09.json','w'),ensure_ascii=False)
