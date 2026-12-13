import json, re, os

OUT = 'work/20261213-1410'
prices = json.load(open(f'{OUT}/prices.json'))
d = json.load(open('deals.json', encoding='utf-8'))
byid = {x['id']: x for x in d['deals']}
rows = []

def ohou(s):
    sale = re.search(r'"sellingPrice":(\d+),"salePrice":(\d+)', s)
    orig = re.search(r'"regularPrice":(\d+)', s)
    sold = ('"isSoldOut":true' in s)
    arr = re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)', s)
    dep = re.search(r'"text":"지금 주문시 %s","values":\["([^"]+)"\]', s)
    free = '무료배송' in s
    return {'sale': int(sale.group(2)) if sale else None, 'orig': int(orig.group(1)) if orig else None,
            'soldout': sold, 'arr': (arr.group(1) + ' 도착 ' + arr.group(2) + '%') if arr else '',
            'dep': dep.group(1) if dep else '', 'freeship': free}

def musinsa(s, gid):
    m = re.search(r'"@type":"Offer","url":"https://www\.musinsa\.com/products/' + gid + r'","price":(\d+)', s)
    st = re.search(r'"@type":"StrikethroughPrice","price":(\d+)', s)
    av = re.search(r'"availability":"https://schema\.org/(\w+)"', s)
    dl = re.search(r'"deliveryExpectedArrival":\[\{[^}]*"expectedDate":"([\d-]+)"[^}]*"koreanWeek":"([^"]+)"', s)
    return {'sale': int(m.group(1)) if m else None, 'orig': int(st.group(1)) if st else None,
            'soldout': bool(av and av.group(1) != 'InStock'),
            'arr': (dl.group(1)[5:].replace('-', '/') + '(' + dl.group(2) + ')') if dl else ''}

def cm29(s):
    m = re.search(r'totalDiscountedItemPrice\\*":\s*(\d+)', s)
    o = re.search(r'"consumerPrice\\*":\s*(\d+)', s) or re.search(r'"normalPrice\\*":\s*(\d+)', s)
    return {'sale': int(m.group(1)) if m else None, 'orig': int(o.group(1)) if o else None,
            'soldout': '"isSoldOut":true' in s.replace('\\"', '"')}

def kakao(s):
    m = re.search(r'"price":(\d+)', s)
    return {'sale': int(m.group(1)) if m else None, 'soldout': '품절' in s}

for p in prices:
    if p['src'] in ('G마켓', '쿠팡'):
        continue
    gid = byid[p['id']]
    fp = f"{OUT}/pages/{p['id']}.html"
    if not os.path.exists(fp):
        rows.append({'id': p['id'], 'src': p['src'], 'status': p.get('status'), 'err': 'no page'})
        continue
    s = open(fp, encoding='utf-8').read()
    r = {'id': p['id'], 'src': p['src'], 'status': p.get('status'), 'card': gid['price'], 'cardWas': gid.get('was')}
    if p['src'] == '오늘의집':
        r.update(ohou(s))
    elif p['src'] == '무신사':
        r.update(musinsa(s, gid['url'].rstrip('/').split('/')[-1]))
    elif p['src'] == '29CM':
        r.update(cm29(s))
    elif p['src'] == '카카오톡딜':
        r.update(kakao(s))
    diff = []
    if r.get('sale') is not None and r['sale'] != gid['price']:
        diff.append(f"price {gid['price']}->{r['sale']}")
    if r.get('orig') is not None and r['orig'] != gid.get('was'):
        diff.append(f"was {gid.get('was')}->{r['orig']}")
    if r.get('soldout'):
        diff.append('SOLDOUT')
    r['diff'] = diff
    rows.append(r)

json.dump(rows, open(f'{OUT}/parsed.json', 'w'), ensure_ascii=False, indent=1)
for r in rows:
    print(json.dumps(r, ensure_ascii=False))
