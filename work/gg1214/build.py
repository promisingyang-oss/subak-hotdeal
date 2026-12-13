import json, re, datetime, unicodedata

TODAY = '2026-12-14'
NOW = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
BASE = 'work/gg1214'

parent_map = {
    '유아동': '유아동', '유아도서': '유아동', '완구/교구': '유아동', '베이비패션': '유아동', '유아용품': '유아동',
    '신발': '패션/잡화', '여성의류': '패션/잡화', '홈웨어': '패션/잡화', '패션/잡화': '패션/잡화',
    '식품': '식품', '신선식품': '식품', '가공식품': '식품', '과자/간식': '식품', '음료/커피': '식품',
    '생활가전': '가전/디지털', '가전/디지털': '가전/디지털',
    '주방용품': '주방용품', '생활용품': '생활용품', '침구': '생활용품', '세탁/청소': '생활용품', '욕실용품': '생활용품', '생활잡화': '생활용품',
    '홈인테리어': '홈인테리어', '패브릭': '홈인테리어', '홈데코/소품': '홈인테리어',
    '여행/티켓': '여행/티켓', '해외숙소': '여행/티켓', '해외여행': '여행/티켓',
}


def rows(path, source):
    out = []
    for line in open(path, encoding='utf-8').read().split('\n'):
        if not line.strip():
            continue
        p = line.split('|')
        code, dealid, deadline, cat, period, img = p[0], p[1], p[2], p[3], p[4], p[5]
        rest = p[6]
        parts = rest.split(';')
        # rest: deadline;orig;disc;price;title;host  (disc may be missing)
        orig = disc = price = None
        title = host = ''
        nums = []
        for seg in parts[1:]:
            m = re.match(r'^([\d,]+)원$', seg.strip())
            if m:
                nums.append(int(re.sub(r'[^0-9]', '', seg)))
                continue
            m = re.match(r'^(\d+)%$', seg.strip())
            if m:
                disc = int(m.group(1))
                continue
            if not title:
                title = seg.strip()
            elif not host:
                host = seg.strip()
        # nums order: orig?, price  (2 => orig, price / 1 => price)
        if len(nums) == 2:
            orig, price = nums
        elif len(nums) == 1:
            price = nums[0]
        out.append(dict(code=code, dealId=dealid, deadline=deadline, cat=cat, period=period, img=img,
                        orig=orig, disc=disc, price=price, title=title, hostName=host, source=source))
    return out


main = rows(BASE + '/raw_main.txt', '인기순')
for r in main:
    if r['code'] == 'DXA4RWFi6Fh':
        r['title'] = '5십만원대~ 일본 오키나와 여행 특가 공구'
fill = rows(BASE + '/raw_fill.txt', '식품 인기순')
assert len(main) == 39, len(main)
assert len(fill) == 11, len(fill)

old = {g['code']: g for g in json.load(open('deals.json'))['gonggu']}

def dates(period):
    d1 = re.match(r'(\d+)/(\d+)', period)
    parts = re.findall(r'~ (\d+)/(\d+)', period)
    start = f'2026-{int(d1.group(1)):02d}-{int(d1.group(2)):02d}'
    end = f'2026-{int(parts[0][0]):02d}-{int(parts[0][1]):02d}' if parts else start
    return start, end


def status_of(start, end, label):
    if label.startswith('오픈') or start > TODAY:
        return '오픈예정'
    if end == TODAY or label.startswith('오늘마감'):
        return '오늘마감'
    return '진행중'


def dday(start, end, label):
    if label.startswith('오픈'):
        return f'오픈 D-{int(start[8:10]) - 14}'
    n = int(end[8:10]) - 14
    return 'D-DAY' if n <= 0 else f'D-{n}'


def image_of(r):
    o = old.get(r['code'])
    if o and o.get('image'):
        return o['image']
    u = r['img']
    return u
def image_fix(code, u):
    # .jpg 변환본이 없는 캐러셀 이미지는 원본 썸네일(webp)을 그대로 쓴다
    if code in ('DWVOsUPEtyf', 'DXOq0sMmjJ6', 'DXaOndGjdA-'):
        return u
    if u.endswith('_thumbnail.webp'):
        return u[:-len('_thumbnail.webp')] + '.jpg'
    return u

# host overrides for codes not in the old list (verified 2026-12-14)
new_host = {
    'DWVOsUPEtyf': dict(host='@little__hyuni', hostName='리틀혀니 | 육아정보 · 공구 · 아동복 · 육아템',
                        linkType='instagram_profile', url='https://www.instagram.com/little__hyuni/'),
    'DXOq0sMmjJ6': dict(host='@chien__j', hostName='시앙제이 정서연 | 84년생 아들맘',
                        linkType='instagram_profile', url='https://www.instagram.com/chien__j/'),
    'DXaOndGjdA-': dict(host='@mukizm', hostName='무끼 | 육아·먹거리·자기관리',
                        linkType='instagram_profile', url='https://www.instagram.com/mukizm/'),
    'DWbt7JNgqjV': dict(host='@jelly_ddori', hostName='젤리또리 l 지혜 l 유나유준맘',
                        linkType='instagram_profile', url='https://www.instagram.com/jelly_ddori/'),
    'DXdOxr9kYuU': dict(host='@todayharu_mom', hostName='하루맘 | 육아꿀팁꿀템•베이비마사지•아기랑여행',
                        linkType='instagram_profile', url='https://www.instagram.com/todayharu_mom/'),
    'DXGrTSlDkNx': dict(host='@tozzi.strong', hostName='셔니맘공구 | 육아•리빙 최저가공구',
                        linkType='instagram_profile', url='https://www.instagram.com/tozzi.strong/'),
    'DWj_88wFzg0': dict(host='@yunu_uno', hostName='유누유노맘 | 육아 큐레이터 | 윤선혜 🎀',
                        linkType='instagram_profile', url='https://www.instagram.com/yunu_uno/'),
    'DXdabmgz_fy': dict(host='@haune_always', hostName='하유네 ꔚ yumi Sim🍀',
                        linkType='instagram_profile', url='https://www.instagram.com/haune_always/'),
    'DWBvSfyEk2v': dict(host='@haune_always', hostName='하유네 ꔚ yumi Sim🍀',
                        linkType='instagram_profile', url='https://www.instagram.com/haune_always/'),
    'DWBghp2m5An': dict(host='@haune_always', hostName='하유네 ꔚ yumi Sim🍀',
                        linkType='instagram_profile', url='https://www.instagram.com/haune_always/'),
    'DWlV42OkjWJ': dict(host='@hr914', hostName='윈윈픽 WINWINPICK 다이어트 이너뷰티 에스테틱화장품',
                        linkType='instagram_profile', url='https://www.instagram.com/hr914/'),
}

host_evidence = {
    'DWVOsUPEtyf': '진행자 계정은 리틀혀니(@little__hyuni)로, 09now가 내려주는 진행자 아이디가 변조값이라 같은 이름으로 이전 회차에서 확인한 계정과 대조했습니다.',
    'DXOq0sMmjJ6': '진행자 계정은 흥플(heungple.com)의 시앙제이 정서연 | 84년생 아들맘(@chien__j) 표기와 09now 진행자명이 같아 @chien__j로 확인했습니다.',
    'DXaOndGjdA-': '진행자 계정은 모아드(moade.app)의 무끼(@mukizm) 12/13 베리네이처 무항생제 한우 & 돼지 모음전(33,000원) 기록과 09now의 상품·가격·오픈일이 일치해 확인했습니다.',
    'DWbt7JNgqjV': '진행자 계정은 젤리또리(@jelly_ddori)로, 같은 이름으로 이전 회차에서 확인한 계정과 대조했습니다.',
    'DXdOxr9kYuU': '진행자 계정은 맘캘린더의 하루맘(@todayharu_mom, 세이펜 5가지 사은품 공구 진행)과 09now 진행자명·상품 구성이 일치해 확인했습니다(09now가 내려준 아이디는 변조값 todayhajk_mom).',
    'DXGrTSlDkNx': '진행자 계정은 셔니맘공구 | 육아•리빙 최저가공구(@tozzi.strong)로, 진행자 본인 블로그에 걸린 인스타그램 프로필 표기가 09now 진행자명과 같아 확인했습니다.',
    'DWj_88wFzg0': '진행자 계정은 유누유노맘(@yunu_uno)으로, 같은 이름으로 이전 회차에서 확인한 계정과 대조했습니다.',
    'DXdabmgz_fy': '진행자 계정은 하유네 ꔚ yumi Sim🍀(@haune_always)로, 같은 이름으로 이전 회차에서 확인한 계정과 대조했습니다.',
    'DWBvSfyEk2v': '진행자 계정은 하유네 ꔚ yumi Sim🍀(@haune_always)로, 같은 이름으로 이전 회차에서 확인한 계정과 대조했습니다.',
    'DWBghp2m5An': '진행자 계정은 하유네 ꔚ yumi Sim🍀(@haune_always)로, 같은 이름으로 이전 회차에서 확인한 계정과 대조했습니다.',
    'DWlV42OkjWJ': '진행자 윈윈픽(@hr914)은 같은 13겹 겹겹이찹쌀떡 공구를 다룬 12/11 확인 기록(네이버 인플루언서·인포크링크로 확인)을 그대로 이어받았습니다.',
}

items = []
rank = 0
new_ids = 0
for r in main + fill:
    rank += 1
    o = old.get(r['code'])
    start, end = dates(r['period'])
    st = status_of(start, end, r['deadline'])
    dd = dday(start, end, r['deadline'])
    item = {}
    item['id'] = o['id'] if o else None
    item['title'] = r['title']
    item['host'] = ''
    item['hostName'] = r['hostName']
    item['category'] = r['cat']
    item['parentCategory'] = parent_map.get(r['cat'], r['cat'])
    item['price'] = r['price']
    item['priceText'] = f"{r['price']:,}원"
    item['originalPrice'] = r['orig']
    item['discount'] = r['disc']
    item['period'] = r['period']
    item['status'] = st
    item['startDate'] = start
    item['endDate'] = end
    item['image'] = image_fix(r['code'], image_of(r))
    item['buyUrl'] = f'https://www.09now.com/go/{r["code"]}'
    item['refUrl'] = f'https://www.09now.com/dp/{r["code"]}'
    item['checked'] = NOW
    item['rank'] = rank
    item['code'] = r['code']
    item['sourceRank'] = r['source']
    item['deadline'] = r['deadline'].rstrip('!')
    item['dDay'] = dd

    # link
    if r['code'] in new_host:
        h = new_host[r['code']]
        item['host'] = h['host']
        item['hostName'] = h['hostName']
        item['linkType'] = h['linkType']
        item['url'] = h['url']
        kind = '진행 중인' if st == '진행중' else ('오늘 마감인' if st == '오늘마감' else '오픈 예정인')
        item['note'] = f"{r['period']} {kind} 공구입니다. 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다. " + host_evidence[r['code']]
    elif o and o.get('url') and o.get('linkType') != '09now':
        item['host'] = o.get('host') or ''
        item['hostName'] = o.get('hostName') or r['hostName']
        item['linkType'] = o['linkType']
        item['url'] = o['url']
        if o['linkType'] == 'instagram_post':
            item['note'] = f"{r['period']} 진행 중인 공구입니다. 공구 오픈을 알리는 진행자 인스타그램 게시물로 연결했습니다."
        else:
            item['note'] = f"{r['period']} 진행 중인 공구입니다. 진행자 인스타그램 프로필로 연결했습니다."
    else:
        item['host'] = ''
        item['linkType'] = '09now'
        item['url'] = f'https://www.09now.com/dp/{r["code"]}'
        kind = '진행 중인' if st == '진행중' else ('오늘 마감인' if st == '오늘마감' else '오픈 예정인')
        item['note'] = f"{r['period']} {kind} 공구입니다. 진행자 인스타그램 계정을 확인하지 못해 09now 상세 페이지로 연결했습니다."

    # summary
    disc = r['disc']
    if disc and r['orig']:
        item['summary'] = f"{r['title']} 공구, {disc}% 할인 {r['price']:,}원(정가 {r['orig']:,}원)"
    else:
        item['summary'] = f"{r['title']} 공구, {r['price']:,}원"
    items.append(item)

# ids for new codes
used = set(i['id'] for i in items if i['id'])
n = 0
for it in items:
    if not it['id']:
        while True:
            n += 1
            cand = f'gg-new-20261214-{n}'
            if cand not in used:
                break
        it['id'] = cand
        used.add(cand)

# keep field order like existing file
order = ['id', 'title', 'host', 'hostName', 'category', 'parentCategory', 'price', 'priceText',
         'originalPrice', 'discount', 'period', 'status', 'startDate', 'endDate', 'image',
         'url', 'buyUrl', 'refUrl', 'linkType', 'summary', 'note', 'checked', 'rank', 'code',
         'sourceRank', 'deadline', 'dDay']
items = [{k: it.get(k) for k in order} for it in items]

json.dump(items, open(BASE + '/_items.json', 'w'), ensure_ascii=False, indent=1)

print('total', len(items))
from collections import Counter
print('status', Counter(i['status'] for i in items))
print('linkType', Counter(i['linkType'] for i in items))
print('new codes not in old:', [i['code'] for i in items if i['code'] not in old])
print('today deadline:', [(i['rank'], i['code'], i['title'][:22]) for i in items if i['status'] == '오늘마감'])
print('open soon:', [(i['rank'], i['code'], i['title'][:22], i['dDay']) for i in items if i['status'] == '오픈예정'])
print('NOW', NOW)
