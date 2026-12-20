# -*- coding: utf-8 -*-
import json, io, urllib.request
from PIL import Image

W = '/workspace/subak-hotdeal/work/20261220-1100'
final = json.load(open(W + '/probe/final_ids.json', encoding='utf-8'))
details = json.load(open(W + '/probe/final_details.json', encoding='utf-8'))
ids = [g for c in final.values() for g in c]
res = {}
bad = []
for g in ids:
    base = details[g]['image']
    u = base + ('&' if '?' in base else '?') + 'w=1200'
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"})
        with urllib.request.urlopen(req, timeout=25) as r:
            data = r.read(); status = r.status; ct = r.headers.get('Content-Type')
        im = Image.open(io.BytesIO(data))
        w, h = im.size
        ok = status == 200 and w >= 640 and h >= 640 and len(data) > 5000
        res[g] = {'url': u, 'status': status, 'w': w, 'h': h, 'bytes': len(data), 'ct': ct, 'ok': ok}
        if not ok: bad.append(g)
        print(g, status, w, h, len(data), ct, 'OK' if ok else 'BAD', flush=True)
    except Exception as e:
        res[g] = {'url': u, 'err': str(e)[:120], 'ok': False}
        bad.append(g)
        print(g, 'ERR', str(e)[:100], flush=True)
json.dump(res, open(W + '/probe/image_check.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('BAD:', bad)
