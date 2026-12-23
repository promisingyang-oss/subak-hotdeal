import json, urllib.request, time
HDR={'Accept':'application/json','Referer':'https://shoppinglive.kakao.com/calendar','User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'}
W='/workspace/subak-hotdeal/work/20261224-0000/live/'
def get(url):
    req=urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())
out={}
for d in range(24,32):
    for tab in ['CATEGORY-2','CATEGORY-7','ALL']:
        url=f"https://shoppinglive.kakao.com/api/v2/live-calendar?tabId={tab}&displayFrom=202612{d:02d}&displayTo=202612{d:02d}&size=200"
        try:
            data=get(url)
        except Exception as e:
            print('ERR',d,tab,e); continue
        out[f"202612{d:02d}_{tab}"]=data
        print(d,tab,len(data.get('contents') or []),flush=True)
        time.sleep(0.3)
json.dump(out,open(W+'kk_cal_1224_00.json','w'),ensure_ascii=False)
