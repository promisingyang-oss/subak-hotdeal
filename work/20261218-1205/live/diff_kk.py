import json,re
d=json.load(open('../../../deals.json'))
have=set()
for l in d['lives']:
    m=re.search(r'/live/(\d+)',l['url'])
    if m: have.add(m.group(1))
kk=json.load(open('kk_cal_1205.json'))
for tab in ['CATEGORY-7','CATEGORY-2']:
    print('===',tab,'unregistered ===')
    seen=set()
    for k,v in sorted(kk.items()):
        if not k.endswith(tab): continue
        for c in (v.get('contents') or []):
            cid=str(c.get('liveContentId'))
            if cid in seen or cid in have: continue
            seen.add(cid)
            prods=[p.get('name') for p in (c.get('mainProducts') or []) if p.get('name')]
            print(c.get('liveStartAt'), cid, '|', (c.get('displayTitle') or '').replace('\n',' ')[:70], '|', ', '.join(prods)[:120])
