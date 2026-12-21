# -*- coding: utf-8 -*-
import json, requests, re, html, time
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept-Language':'ko-KR,ko;q=0.9'}
d=json.load(open('/workspace/subak-hotdeal/deals.json'))
res={}
for x in d['weekend']:
    try:
        r=requests.get(x['url'],timeout=25,headers=H,allow_redirects=True)
        t=re.search(r'<title>(.*?)</title>',r.text,re.S)
        title=re.sub(r'\s+',' ',html.unescape(t.group(1))).strip()[:90] if t else ''
        res[x['id']]={'status':r.status_code,'len':len(r.text),'title':title,
                      'has27': any(k in r.text for k in ['12.27','12/27','12월 27','2026-12-27','12. 27']),
                      'has26': any(k in r.text for k in ['12.26','12/26','12월 26','2026-12-26','12. 26']),
                      'has22': any(k in r.text for k in ['12.22','12/22','12월 22','2026-12-22','12. 22'])}
        print(x['id'], r.status_code, len(r.text), '26' if res[x['id']]['has26'] else '-', '27' if res[x['id']]['has27'] else '-', '22' if res[x['id']]['has22'] else '-', title[:55], flush=True)
    except Exception as e:
        res[x['id']]={'error':str(e)[:120]}
        print(x['id'],'ERR',str(e)[:90],flush=True)
    time.sleep(0.1)
json.dump(res,open('wk_recheck.json','w'),ensure_ascii=False,indent=1)
