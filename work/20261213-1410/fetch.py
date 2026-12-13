import json, re, time, os
from curl_cffi import requests as cr

OUT = 'work/20261213-1410'
os.makedirs(OUT + '/pages', exist_ok=True)
d = json.load(open('deals.json', encoding='utf-8'))
H = {'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
     'Accept-Language': 'ko-KR,ko;q=0.9'}

# 0) coupang representative block check (single request)
cap = [x for x in d['deals'] if x['source'] == '쿠팡'][0]
try:
    r = cr.get(cap['url'], headers=H, impersonate='safari', timeout=25)
    print(json.dumps({'id': cap['id'], 'src': '쿠팡', 'status': r.status_code, 'len': len(r.text),
                      'title': (re.search(r'<title>([^<]*)</title>', r.text) or [None, ''])[1][:60]}))
except Exception as e:
    print(json.dumps({'id': cap['id'], 'src': '쿠팡', 'err': str(e)[:100]}))

targets = [x for x in d['deals'] if x['checked'] == '2026-12-13 12:12' and x['source'] != '쿠팡']
print('targets', len(targets))
res = []
for x in targets:
    info = {'id': x['id'], 'src': x['source']}
    try:
        r = cr.get(x['url'], headers=H, impersonate='safari', timeout=25)
        s = r.text
        open(f"{OUT}/pages/{x['id']}.html", 'w', encoding='utf-8').write(s)
        info['status'] = r.status_code
        info['len'] = len(s)
    except Exception as e:
        info['err'] = str(e)[:120]
    res.append(info)
    print(json.dumps(info, ensure_ascii=False))
    time.sleep(0.8)
json.dump(res, open(f'{OUT}/prices.json', 'w'), ensure_ascii=False, indent=1)
