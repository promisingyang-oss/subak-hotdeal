import json, re, os
from collections import Counter

BASE = 'work/gg1211'
TODAY = '2026-12-11'
CHECKED = '2026-12-11 07:50'

def rows(path):
    out = []
    for line in open(path, encoding='utf-8').read().split('\n'):
        if not line.strip():
            continue
        p = line.split('|')
        out.append(dict(code=p[0], dealId=p[1], deadline=p[2], cat=p[3], period=p[4], poster=p[5],
                        orig=p[6], disc=p[7], price=p[8], title=p[9]))
    return out

main = rows(BASE + '/raw_main.txt')
fill = rows(BASE + '/raw_fill.txt')
assert len(main) == 39 and len(fill) == 11, (len(main), len(fill))

old = {g['code']: g for g in json.load(open('deals.json'))['gonggu']}

parent_map = {'유아동': '유아동', '유아도서': '유아동', '완구/교구': '유아동', '베이비패션': '유아동', '유아용품': '유아동',
              '신발': '패션/잡화', '여성의류': '패션/잡화', '홈웨어': '패션/잡화',
              '식품': '식품', '신선식품': '식품', '가공식품': '식품', '과자/간식': '식품', '음료/커피': '식품',
              '생활가전': '가전/디지털', '가전/디지털': '가전/디지털',
              '주방용품': '주방용품', '생활용품': '생활용품', '침구': '생활용품', '세탁/청소': '생활용품', '욕실용품': '생활용품', '생활잡화': '생활용품',
              '홈인테리어': '홈인테리어', '패브릭': '홈인테리어', '홈데코/소품': '홈인테리어',
              '여행/티켓': '여행/티켓', '해외숙소': '여행/티켓', '해외여행': '여행/티켓'}

def num(s):
    return int(re.sub(r'[^0-9]', '', s)) if s else None

def dates(period):
    d1 = re.match(r'(\d+)/(\d+)', period)
    d2 = re.findall(r'~ (\d+)/(\d+)', period)
    start = f'2026-{int(d1.group(1)):02d}-{int(d1.group(2)):02d}'
    end = f'2026-{int(d2[0][0]):02d}-{int(d2[0][1]):02d}' if d2 else start
    return start, end

def status_of(start, end, label):
    if label.startswith('오픈') or start > TODAY:
        return '오픈예정'
    if end == TODAY or label.startswith('오늘마감') or '시간뒤 마감' in label or '분뒤' in label:
        return '오늘마감'
    return '진행중'

def dday(start, end, label):
    if label.startswith('오픈'):
        return f'오픈 D-{int(start[8:10]) - 11}'
    n = int(end[8:10]) - 11
    if n <= 0:
        return 'D-DAY'
    return f'D-{n}'

new_host = {
    'DXLD4neSBYS': dict(host='@yunu_uno', hostName='유누유노맘 | 육아 큐레이터 | 윤선혜 🎀', linkType='instagram_post',
                        url='https://www.instagram.com/p/DgxSAwSEsmB/',
                        note='12/10 오픈해 12/13까지 진행하는 아기상어 뮤직플레이세트·기타·스피너 크리스마스 핫딜 공구입니다. 진행자 유누유노맘(@yunu_uno)의 12/10 게시물을 직접 열어 상품·기간(12/10~12/13)을 확인해 연결했습니다.'),
    'DXJKhVKEwsN': dict(host='@hazzang_tips', hostName='하짱네🏡 | 꿀팁 • 육아살림템 | 김지수', linkType='instagram_post',
                        url='https://www.instagram.com/p/Dgv7J-Zpepb/',
                        note='12/10 오픈해 12/14까지 진행하는 야물야물 20권 전집(마지막 공구) 공구입니다. 진행자 하짱네(@hazzang_tips)의 야물야물 오픈 게시물을 직접 열어 기간·가격(110,000원→77,000원)을 확인했습니다.'),
    'DWfnCijCxu_': dict(host='@jelly_ddori', hostName='젤리또리 l 지혜 l 유나유준맘', linkType='instagram_post',
                        url='https://www.instagram.com/reel/DgwR9aATUTQ/',
                        note='12/9 오픈해 오늘(12/11) 마감하는 모오아 스르륵 가구패드 공구입니다. 진행자 젤리또리(@jelly_ddori)의 릴스(하이체어·가구 이동 소리 후기, 마감 안내)를 직접 열어 확인했습니다.'),
    'DXhEodcEs85': dict(host='@rori.an', hostName='로리안 | 𝘎𝘰𝘰𝘥 𝘵𝘩𝘪𝘯𝘨 𝘧𝘪𝘯𝘥𝘦𝘳🔎', linkType='instagram_profile',
                        url='https://www.instagram.com/rori.an/',
                        note='12/10 오픈해 12/13까지 진행하는 에듀플레이어 EA1000C/D CD·DVD 플레이어 공구입니다. 진행자 로리안(@rori.an)은 맘캘린더 로리안 일정과 인포크링크(rori.an)·네이버 블로그 공지로 확인했고, 이번 회차 오픈 게시물은 특정하지 못해 프로필로 연결했습니다.'),
    'DWirHJBCmyY': dict(host='@jelly_ddori', hostName='젤리또리 l 지혜 l 유나유준맘', linkType='instagram_post',
                        url='https://www.instagram.com/p/Dgv7uBIE2A8/',
                        note='12/10 오픈해 12/13까지 진행하는 바브레 아기변기·휴대용변기 모음전(5차) 공구입니다. 진행자 젤리또리(@jelly_ddori)의 12/9 게시물을 직접 열어 바브레 변기 모음전 오픈·12/13 마감을 확인했습니다.'),
    'DXg19tGkRKl': dict(host='@hadamzzang', hostName='하담이네 | 엄마가 고른 육아·살림 PICK ꙳₊⁺⋆🪄', linkType='instagram_post',
                        url='https://www.instagram.com/p/DgtTjSHE3RE/',
                        note='12/9 오픈해 오늘(12/11) 마감하는 호들 낮잠이불 공구입니다. 진행자 하담이네(@hadamzzang)의 "호들 낮잠이불 OPEN" 게시물을 직접 열어 공구 기간(12/9~12/11)을 확인했습니다.'),
    'DXGVVlkkZ2U': dict(host='@hr914', hostName='윈윈픽 WINWINPICK 다이어트 이너뷰티 에스테틱화장품', linkType='instagram_profile',
                        url='https://www.instagram.com/hr914/',
                        note='오늘(12/11) 오픈해 12/18까지 진행하는 13겹 겹겹이찹쌀떡(택배) 공구입니다. 진행자 윈윈픽(@hr914)은 네이버 인플루언서·인포크링크로 확인했고, 오늘 오픈 게시물은 특정하지 못해 프로필로 연결했습니다.'),
    'DXP7aPki_MT': dict(host='@mipp.ju', hostName='미쁘주 · 장주혜 | 리빙 · 육아템', linkType='instagram_profile',
                        url='https://www.instagram.com/mipp.ju/',
                        note='12/5 오픈해 12/12까지 진행하는 코즈 러플 사계절 모달 이불 & 패드 공구입니다. 진행자 미쁘주(@mipp.ju) 계정은 확인했고, 이번 회차 게시물은 특정하지 못해 프로필로 연결했습니다.'),
}
summary_fix = {
    'DXLD4neSBYS': '아기상어 뮤직플레이세트·기타·스피너 크리스마스 핫딜 공구, 51% 할인 9,800원(정가 20,000원)',
    'DXJKhVKEwsN': '야물야물 그림책 20권 전집(마지막 공구) 공구, 30% 할인 77,000원(정가 110,000원)',
    'DWfnCijCxu_': '모오아 스르륵 가구패드(붙이는형·캡형) 공구, 1팩 8개입 9,900원',
    'DXhEodcEs85': '에듀플레이어 EA1000C/D 스탠드형 CD·DVD 플레이어 공구, 22% 할인 69,800원(정가 89,800원)',
    'DWirHJBCmyY': '바브레 아기변기·소변기·휴대용변기 모음전 공구, 16,800원',
    'DXg19tGkRKl': '호들 비건 오가닉 낮잠이불(일체형·분리형) 공구, 34% 할인 199,000원(정가 301,000원)',
    'DXGVVlkkZ2U': '13겹 겹겹이찹쌀떡(초코·말차·왁뿌) 택배 공구, 81% 할인 14,900원(정가 78,000원)',
    'DXP7aPki_MT': '코즈 러플 사계절 모달 이불 & 패드 공구, 60% 할인 39,800원(정가 99,800원)',
}

seq = [(r, '인기순') for r in main] + [(r, '식품 인기순') for r in fill[:8]] + [(r, '생활용품 인기순') for r in fill[8:]]
assert len(seq) == 50

items = []
diffs = []
rank = 0
for r, source_rank in seq:
    rank += 1
    code = r['code']
    o = old.get(code, {})
    start, end = dates(r['period'])
    status = status_of(start, end, r['deadline'])
    price = num(r['price'])
    orig = num(r['orig']) if r['orig'] else None
    disc = num(r['disc']) if r['disc'] else None
    image = r['poster'].replace('_thumbnail.webp', '.jpg')
    if code in ('DWe8gSUEVak', 'DWYVMP7AfyB'):
        image = r['poster'].replace('_thumbnail.webp', '_high.webp')
    item = dict(o) if o else {}
    item['id'] = o.get('id') or f'gg-new-20261211-{rank}'
    item['title'] = r['title'] if code in new_host else (o.get('title') or r['title'])
    item['category'] = r['cat']
    item['parentCategory'] = parent_map.get(r['cat'], r['cat'])
    item['price'] = price
    item['priceText'] = f'{price:,}원'
    item['originalPrice'] = orig
    item['discount'] = disc
    item['period'] = r['period']
    item['status'] = status
    item['startDate'] = start
    item['endDate'] = end
    item['image'] = image
    item['buyUrl'] = f'https://www.09now.com/go/{code}'
    item['refUrl'] = f'https://www.09now.com/dp/{code}'
    item['checked'] = CHECKED
    item['rank'] = rank
    item['code'] = code
    item['sourceRank'] = source_rank
    item['deadline'] = r['deadline']
    item['dDay'] = dday(start, end, r['deadline'])
    if code in new_host:
        item.update(new_host[code])
    if code in summary_fix:
        item['summary'] = summary_fix[code]
    if not item.get('summary'):
        item['summary'] = item['title']
    if not item.get('url'):
        item['linkType'] = '09now'
        item['url'] = item['refUrl']
    item.setdefault('note', '')
    if code not in new_host and (not o or '회차' in o.get('note', '')):
        lt = item.get('linkType')
        if lt == 'instagram_post':
            base = f"{r['period']} 공구 오픈을 알리는 진행자 인스타그램 게시물로 연결했습니다."
        elif lt == 'instagram_profile':
            base = f"{r['period']} 공구로, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다."
        else:
            base = "진행자 인스타그램 계정을 확인하지 못해 09now 상품 상세로 연결했습니다."
        if o and o.get('period') != r['period']:
            base += f" ({o['period']} 회차에서 이어져 기간·가격은 09now의 오늘 값을 따랐습니다.)"
        item['note'] = base
    items.append(item)
    if o and (o.get('period') != r['period'] or o.get('price') != price or o.get('discount') != disc):
        diffs.append((rank, code, o.get('period'), r['period'], o.get('price'), price, o.get('originalPrice'), orig, o.get('discount'), disc))

json.dump({'gonggu': items}, open(BASE + '/_built.json', 'w'), ensure_ascii=False, indent=1)
print('built', len(items))
print('status', Counter(i['status'] for i in items))
print('link', Counter(i['linkType'] for i in items))
print('sourceRank', Counter(i['sourceRank'] for i in items))
print('missing host:', [(i['rank'], i['code'], i['title'][:20]) for i in items if not i.get('host')])
print('--- changed items vs yesterday ---')
for d in diffs:
    print(d)
print('--- no-note items:', [i['code'] for i in items if not i['note']])
print('--- old codes dropped:')
for c in old:
    if c not in {i['code'] for i in items}:
        print(' ', c, old[c]['title'][:30], old[c]['endDate'], old[c]['status'])
