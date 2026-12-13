from curl_cffi import requests as cr
import sys, json, os
ids=['3035712','4137145','4182134','4041706','1827083','4226936','4264902','4008768','4137156','4054654','3035734','3618992','3559531','4153054','2667430','3217301','3449050','3725391','3808163']
s=cr.Session(impersonate='chrome124')
for gid in ids:
    try:
        r=s.get(f'https://store.ohou.se/goods/{gid}', timeout=30)
        open(f'ohou_{gid}.html','w').write(r.text)
        print(gid, r.status_code, len(r.text))
    except Exception as e:
        print(gid,'ERR',repr(e)[:120])
