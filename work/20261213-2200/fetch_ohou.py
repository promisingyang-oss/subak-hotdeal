from curl_cffi import requests as cr
import sys, re
ids=sys.argv[1:]
s=cr.Session(impersonate='chrome124')
for gid in ids:
    try:
        r=s.get(f'https://store.ohou.se/goods/{gid}', timeout=30)
        open(f'ohou_{gid}.html','w').write(r.text)
        print(gid, r.status_code, len(r.text))
    except Exception as e:
        print(gid,'ERR',repr(e)[:100])
