from curl_cffi import requests as cr
import json
d=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=set(json.load(open('/workspace/subak-hotdeal/work/20261219-1000/targets.json')))
sel=[x for x in d['deals'] if x['id'] in targets and x['source']=='G마켓']
for x in sel[:2]:
    for im in ('chrome124','chrome110','safari184'):
        try:
            r=cr.get(x['url'], impersonate=im, timeout=25, headers={'Accept-Language':'ko-KR,ko;q=0.9'})
            print(x['id'], im, r.status_code, len(r.text))
        except Exception as e:
            print(x['id'], im, 'ERR', str(e)[:120])
# coupang probe
for im in ('chrome124','chrome110'):
    try:
        r=cr.get('https://www.coupang.com/vp/products/6904721397', impersonate=im, timeout=25, headers={'Accept-Language':'ko-KR,ko;q=0.9'})
        print('coupang', im, r.status_code, len(r.text), repr(r.text[:100]))
    except Exception as e:
        print('coupang', im, 'ERR', str(e)[:120])
