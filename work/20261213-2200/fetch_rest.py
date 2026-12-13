from curl_cffi import requests as cr
import sys
s=cr.Session(impersonate='chrome124')
tests={
 'musinsa':'https://www.musinsa.com/products/5734671',
 'cm29':'https://www.29cm.co.kr/products/3604529',
}
for k,u in tests.items():
    try:
        r=s.get(u, timeout=30)
        open(f'{k}_test.html','w').write(r.text)
        print(k, r.status_code, len(r.text))
    except Exception as e:
        print(k,'ERR',repr(e)[:120])
