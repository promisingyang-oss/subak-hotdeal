from curl_cffi import requests as cr
ids=['4233225','4230690','3797088','491729','3477564','3795247','3827559','3390577','3218279','4101730','4137121','2180249','4169247','3490248','4227549','3858894','4101909','1512647','2431516','4008496','4018472']
s=cr.Session(impersonate='chrome124')
for gid in ids:
    try:
        r=s.get(f'https://store.ohou.se/goods/{gid}', timeout=30)
        open(f'pages/ohou_{gid}.html','w').write(r.text)
        print(gid, r.status_code, len(r.text))
    except Exception as e:
        print(gid,'ERR',repr(e)[:120])
