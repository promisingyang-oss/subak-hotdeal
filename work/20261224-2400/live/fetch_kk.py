import json, urllib.request, time, datetime
HDR={'Accept':'application/json','Referer':'https://shoppinglive.kakao.com/calendar','User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'}
def get(url):
    req=urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())
out={}
start=datetime.date(2026,12,25)
for k in range(9):
    dd=start+datetime.timedelta(days=k)
    ymd=dd.strftime('%Y%m%d')
    for tab in ['CATEGORY-2','CATEGORY-7','ALL']:
        url=f"https://shoppinglive.kakao.com/api/v2/live-calendar?tabId={tab}&displayFrom={ymd}&displayTo={ymd}&size=200"
        try:
            data=get(url)
        except Exception as e:
            print('ERR',dd,tab,e); continue
        out[f"{ymd}_{tab}"]=data
        print(dd,tab,len(data.get('contents') or []),flush=True)
        time.sleep(0.3)
json.dump(out,open('kk_cal_1224_24.json','w'),ensure_ascii=False)
