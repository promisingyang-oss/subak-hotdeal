from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261222-2200"
s = cr.Session(impersonate='chrome124')
def parse(h):
    root = lxml.html.fromstring(h)
    res = {}
    for a in root.xpath('//a[contains(@href,"/goods/")]'):
        m = re.search(r'/goods/(\d+)', a.get('href', ''))
        if not m: continue
        gid = m.group(1)
        li = a.xpath('ancestor::li[1]')
        el = li[0] if li else a
        for st in el.xpath('.//style'): st.drop_tree()
        txt = ' | '.join(x.strip() for x in el.itertext() if x.strip())
        img = el.xpath('.//img/@src')
        if gid not in res and txt:
            res[gid] = {'txt': txt[:300], 'img': img[0] if img else ''}
    return res
queries = ['짱죽', '아이꼬야', '배냇밀', '앱솔루트', '아이엠마더', '임페리얼XO', '트루맘', '아기이유식', '이유식 냉장', '이유식 반찬', '아기과자', '핑거푸드', '유아간식', '아기치즈', '아기요거트']
out = json.load(open(W + '/probe_cats.json', encoding='utf-8'))
for q in queries:
    u = 'https://ohou.se/search/index?query=' + urllib.parse.quote(q) + '&order=popular'
    try:
        r = s.get(u, timeout=30, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        res = parse(r.text)
        print(q, r.status_code, len(res), flush=True)
        for gid, info in res.items():
            info.setdefault('qs', []).append(q)
            out.setdefault(gid, info)
    except Exception as e:
        print(q, 'ERR', str(e)[:80], flush=True)
    time.sleep(0.4)
json.dump(out, open(W + '/probe_cats.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(out))
