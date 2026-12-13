from curl_cffi import requests as cr
imps=['chrome99','chrome110','chrome120','chrome120_android','safari15_5','safari17_2_ios','safari17_0','safari15_3']
urls={'musinsa':'https://www.musinsa.com/products/5734671','cm29':'https://www.29cm.co.kr/products/3604529'}
for k,u in urls.items():
    for imp in imps:
        try:
            r=cr.get(u, impersonate=imp, timeout=25)
            print(k, imp, r.status_code, len(r.text))
            if r.status_code==200:
                open(f'{k}_test.html','w').write(r.text); break
        except Exception as e:
            print(k, imp,'ERR',repr(e)[:80])
