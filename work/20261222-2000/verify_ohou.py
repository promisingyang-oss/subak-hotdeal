import json, re, time
from curl_cffi import requests as cr
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261222-2000"
d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset and x['source'] == '오늘의집']
print('targets', len(sel), flush=True)
s = cr.Session(impersonate='chrome124')
res = {}
for x in sel:
    gid = x['url'].split('/goods/')[1].split('?')[0]
    try:
        r = s.get('https://store.ohou.se/goods/' + gid, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
    except Exception as e:
        print(x['id'], gid, 'ERR', e, flush=True)
        continue
    h = r.text
    open(W + '/pages/%s.html' % x['id'], 'w', encoding='utf-8').write(h)

    def g(k):
        m = re.search(r'"%s":\s*"?([^,}"]+)"?' % k, h)
        return m.group(1) if m else None
    row = dict(status=r.status_code, price=g('sellingPrice'), reg=g('regularPrice'), sold=g('isSoldOut'), buy=g('isBuyable'), disc=g('discountRate'), rev=g('reviewCount'), rate=g('reviewScore'), sold_word=('품절' in h))
    res[x['id']] = row
    flag = 'OK' if (row['price'] and int(row['price']) == x['price']) else 'DIFF'
    print(x['id'], gid, flag, 'card', x['price'], x.get('was'), x.get('disc'), '| live', row['price'], row['reg'], 'disc', row['disc'], 'sold', row['sold'], 'buy', row['buy'], 'rev', row['rev'], '품절단어', row['sold_word'], 'http', row['status'], len(h), flush=True)
    time.sleep(0.5)
json.dump(res, open(W + '/verify_ohou.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
