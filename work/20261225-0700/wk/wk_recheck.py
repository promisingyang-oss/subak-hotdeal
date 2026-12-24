# -*- coding: utf-8 -*-
import json, re, html, time
import requests
from concurrent.futures import ThreadPoolExecutor
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36','Accept-Language':'ko-KR,ko;q=0.9'}
d=json.load(open('/workspace/subak-hotdeal/deals.json'))
def check(x):
    try:
        r=requests.get(x['url'],timeout=20,headers=H,allow_redirects=True)
        t=re.search(r'<title>(.*?)</title>',r.text,re.S)
        title=re.sub(r'\s+',' ',html.unescape(t.group(1))).strip()[:90] if t else ''
        return x['id'], {'status':r.status_code,'len':len(r.text),'title':title,'final':r.url[:160]}
    except Exception as e:
        return x['id'], {'error':str(e)[:120]}
res={}
with ThreadPoolExecutor(max_workers=6) as ex:
    for i,rec in ex.map(check, d['weekend']):
        res[i]=rec
        print(i, rec.get('status') or rec.get('error'), rec.get('len',''), (rec.get('title') or '')[:55], rec.get('final','')[:70], flush=True)
json.dump(res,open('wk_recheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
