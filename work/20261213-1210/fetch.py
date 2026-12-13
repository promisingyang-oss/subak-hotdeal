import json, re, time, os
from curl_cffi import requests as cr

OUT = 'work/20261213-1210'
os.makedirs(OUT + '/pages', exist_ok=True)
d = json.load(open('deals.json', encoding='utf-8'))
H = {'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
     'Accept-Language': 'ko-KR,ko;q=0.9'}

# 0) coupang representative block check
cap = [x for x in d['deals'] if x['source'] == '쿠팡'][0]
try:
    r = cr.get(cap['url'], headers=H, impersonate='safari', timeout=25)
    print(json.dumps({'id': cap['id'], 'src': '쿠팡', 'status': r.status_code, 'len': len(r.text),
                      'title': (re.search(r'<title>([^<]*)</title>', r.text) or [None, ''])[1][:60]}))
except Exception as e:
    print(json.dumps({'id': cap['id'], 'src': '쿠팡', 'err': str(e)[:100]}))

targets = [x for x in d['deals'] if x['checked'] == '2026-12-13 10:13' and x['source'] != '쿠팡']
print('targets', len(targets))
res = []
for x in targets:
    info = {'id': x['id'], 'src': x['source'], 'card': x['price'], 'cardWas': x.get('was'),
            'cardCond': x.get('condition', '')}
    try:
        r = cr.get(x['url'], headers=H, impersonate='safari', timeout=25)
        s = r.text
        open(f"{OUT}/pages/{x['id']}.html", 'w', encoding='utf-8').write(s)
        info['status'] = r.status_code
        info['len'] = len(s)
        if x['source'] == '오늘의집':
            m = re.search(r'"salePrice":(\d+)', s)
            n = re.search(r'"originalPrice":(\d+)', s)
            info['sale'] = int(m.group(1)) if m else None
            info['orig'] = int(n.group(1)) if n else None
            info['soldout'] = ('"isSoldOut":true' in s) or ('일시품절' in s)
            dd = re.search(r'(\d+/\d+\([월화수목금토일]\)) 이내 도착 예정 (\d+)%', s)
            info['deliv'] = dd.group(0) if dd else ''
            ds = re.search(r'(지금 주문시[^<]{0,12}출발)', s)
            info['start'] = ds.group(1) if ds else ''
            sm = re.search(r'제주도/도서산간 지역 ([0-9,]+)원', s)
            info['jeju'] = sm.group(1) if sm else ''
            info['freeship'] = ('무료배송' in s)
            rv = re.search(r'"reviewCount":(\d+)', s)
            info['reviews'] = rv.group(1) if rv else ''
        elif x['source'] == '무신사':
            j = json.loads(s) if s.strip().startswith('{') else None
            info['raw'] = s[:300] if j is None else ''
            if j:
                g = j.get('data', {})
                info.update({'sale': g.get('finalPrice') or g.get('price'), 'orig': g.get('normalPrice'),
                             'soldout': g.get('isSoldOut'), 'name': g.get('goodsName', '')})
        elif x['source'] == '29CM':
            t = s.replace('\\"', '"')
            m = re.search(r'totalDiscountedItemPrice\\*":\s*(\d+)', s)
            info['sale'] = int(m.group(1)) if m else None
            m2 = re.search(r'itemPrice\\*":\s*(\d+)', s)
            info['orig'] = int(m2.group(1)) if m2 else None
            info['soldout'] = ('"isSoldOut":true' in t)
            ti = re.search(r'"name":"([^"]{5,120})"', t)
            info['name'] = ti.group(1) if ti else ''
        elif x['source'] == 'G마켓':
            m = re.search(r'"Price":\s*"?([\d,]+)', s)
            info['sale'] = int(m.group(1).replace(',', '')) if m else None
            m2 = re.search(r'"OriginPrice":\s*"?([\d,]+)', s)
            info['orig'] = int(m2.group(1).replace(',', '')) if m2 else None
            info['soldout'] = ('일시품절' in s) or ('"SoldOut":true' in s)
            dd = re.search(r'(\d+/\d+\([월화수목금토일]\)) 출발 예정', s)
            info['start'] = dd.group(0) if dd else ''
            sh = re.search(r'배송비\s*([\d,]+)원', s)
            info['shipping'] = sh.group(1) if sh else ''
        elif x['source'] == '카카오톡딜':
            m = re.search(r'"price":(\d+)', s)
            info['sale'] = int(m.group(1)) if m else None
            m2 = re.search(r'정가: ([\d,]+)원', s)
            info['orig'] = int(m2.group(1).replace(',', '')) if m2 else None
            info['soldout'] = ('품절' in s)
    except Exception as e:
        info['err'] = str(e)[:120]
    res.append(info)
    print(json.dumps(info, ensure_ascii=False))
    time.sleep(0.8)
json.dump(res, open(f'{OUT}/prices.json', 'w'), ensure_ascii=False, indent=1)
