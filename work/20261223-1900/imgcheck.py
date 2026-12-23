# -*- coding: utf-8 -*-
import json, io, sys
from curl_cffi import requests as cr
from PIL import Image
W = "/workspace/subak-hotdeal/work/20261223-1900"
vc = json.load(open(W + '/verify_cands.json', encoding='utf-8'))
gids = [x.strip() for x in open(sys.argv[1]) if x.strip()]
s = cr.Session(impersonate='chrome124')
import os
out = json.load(open(W + '/imgcheck.json', encoding='utf-8')) if os.path.exists(W + '/imgcheck.json') else {}
for g in gids:
    r = vc[g]
    urls = [u for u in [r.get('ogimg'), r.get('image')] if u]
    # prefer ogimg; if its size too small use image
    best = None
    for u in dict.fromkeys(urls):
        try:
            rr = s.get(u, timeout=40, headers={'User-Agent': 'Mozilla/5.0'})
            try:
                im = Image.open(io.BytesIO(rr.content)); w, h = im.size
            except Exception:
                w = h = None
            ok = rr.status_code == 200 and w and min(w, h) >= 640
            rec = {'url': u, 'status': rr.status_code, 'w': w, 'h': h, 'len': len(rr.content), 'ok': ok}
            print(g, rec, flush=True)
            if ok:
                best = rec; break
            if best is None:
                best = rec
        except Exception as e:
            print(g, 'ERR', u, str(e)[:100], flush=True)
    out[g] = best or {'ok': False}
json.dump(out, open(W + '/imgcheck.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('bad:', [g for g, v in out.items() if not v.get('ok')])
