# -*- coding: utf-8 -*-
import json, urllib.request, io, sys
from PIL import Image

path = "/workspace/subak-hotdeal/work/draft_gonggu.json"
d = json.load(open(path))
rows = d["gonggu"]
bad = []
for x in rows:
    u = x["image"]
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = r.read()
            status = r.status
        im = Image.open(io.BytesIO(data))
        w, h = im.size
        ok = status == 200 and w >= 300 and h >= 300
        if not ok:
            bad.append((x["rank"], x["code"], status, w, h, u))
        print("%2d %s %s %dx%d %d" % (x["rank"], x["code"], status, w, h, len(data)))
    except Exception as e:
        bad.append((x["rank"], x["code"], "ERR", str(e), u))
        print("%2d %s ERR %s" % (x["rank"], x["code"], e))
print("BAD:", bad)
from collections import Counter
print("size min/max computed above")
