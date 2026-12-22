import re, json, time
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W="/workspace/subak-hotdeal/work/20261222-1400"
d=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=set(json.load(open(W+'/targets.json')))
sel=[x for x in d['deals'] if x['id'] in targets and x['source']=='G마켓']
print('gm targets',len(sel),flush=True)
out={}
for x in sel:
    code=re.search(r'goodscode=(\d+)',x['url'],re.I).group(1)
    url='https://item.gmarket.co.kr/Item?goodscode='+code
    done=False
    for prof in ['chrome124','chrome110','safari184']:
        try:
            r=cr.get(url, impersonate=prof, timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
            ok = r.status_code==200 and len(r.text)>20000
            print(x['id'],code,prof,r.status_code,len(r.text),'OK' if ok else '',flush=True)
            if ok:
                h=r.text
                open(W+'/pages/gm-%s.html'%code,'w',encoding='utf-8').write(h)
                m=re.search(r'<title>(.*?)</title>',h,re.S); title=m.group(1).strip() if m else None
                print(' title', (title or '')[:120])
                for k in ['price','salePrice','normalPrice','discountRate','finalPrice']:
                    print(' ',k, re.findall(r'"%s"\s*:\s*([0-9"\']+)'%k,h)[:6])
                # find exact numeric tokens for card price/was
                print(' card price token:', re.findall(r'[^0-9]%d[^0-9]'%x['price'], h.replace(',',''))[:5],
                      'was token:', re.findall(r'[^0-9]%d[^0-9]'%x['was'], h.replace(',',''))[:5])
                print(' 품절:', '품절' in h, '판매종료:', '판매종료' in h, '구매하기:', '구매하기' in h)
                out[x['id']]={'code':code,'title':title,'http':r.status_code,'len':len(h),'prof':prof,'soldout_word':'품절' in h,'end_word':'판매종료' in h,'buy_word':'구매하기' in h,
                              'price_tokens':re.findall(r'"price"\s*:\s*"?([0-9]+)',h)[:8], 'sale_tokens':re.findall(r'"salePrice"\s*:\s*"?([0-9]+)',h)[:8], 'normal_tokens':re.findall(r'"normalPrice"\s*:\s*"?([0-9]+)',h)[:8]}
                done=True
                break
        except Exception as e:
            print(x['id'],code,prof,'ERR',str(e)[:100],flush=True)
        time.sleep(1)
    if not done: print(x['id'],code,'ALLFAIL',flush=True)
json.dump(out,open(W+'/verify_gm.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
