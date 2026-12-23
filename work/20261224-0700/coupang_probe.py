from curl_cffi import requests as cr
for im in ('chrome124', 'chrome110'):
    try:
        r = cr.get('https://www.coupang.com/vp/products/6904721397', impersonate=im, timeout=25, headers={'Accept-Language': 'ko-KR,ko;q=0.9'})
        print(im, r.status_code, len(r.text), repr(r.text[:100]))
    except Exception as e:
        print(im, 'ERR', str(e)[:120])
