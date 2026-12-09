import json, re, os
from collections import Counter

BASE = 'work/gg1210'
TODAY = '2026-12-10'
CHECKED = '2026-12-10 07:10'

def rows(path):
    out = []
    for line in open(path, encoding='utf-8').read().split('\n'):
        if not line.strip():
            continue
        p = line.split('|')
        out.append(dict(code=p[0], dealId=p[1], deadline=p[2], cat=p[3], catParent=p[4],
                        period=p[5], prices=p[6], disc=p[7], poster=p[8], title=p[9]))
    return out

main = rows(BASE + '/raw_main.txt')
fill = rows(BASE + '/raw_fill.txt')
assert len(main) == 39 and len(fill) == 11, (len(main), len(fill))

old = {g['code']: g for g in json.load(open('deals.json'))['gonggu']}

parent_map = {'유아동': '유아동', '유아도서': '유아동', '완구/교구': '유아동', '베이비패션': '유아동', '유아용품': '유아동',
              '신발': '패션/잡화', '여성의류': '패션/잡화', '홈웨어': '패션/잡화',
              '식품': '식품', '신선식품': '식품', '가공식품': '식품', '과자/간식': '식품', '음료/커피': '식품',
              '생활가전': '가전/디지털', '가전/디지털': '가전/디지털',
              '주방용품': '주방용품', '생활용품': '생활용품', '침구': '생활용품', '세탁/청소': '생활용품', '욕실용품': '생활용품',
              '홈인테리어': '홈인테리어', '패브릭': '홈인테리어',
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
    if end == TODAY or label.startswith('오늘마감') or '시간뒤' in label or '분뒤' in label:
        return '오늘마감'
    return '진행중'

def dday(label):
    m = re.match(r'(마감|오픈) (\d+)일전', label)
    if m:
        return ('D-' if m.group(1) == '마감' else '오픈 D-') + m.group(2)
    if label.startswith('오늘마감') or '시간뒤' in label or '분뒤' in label:
        return 'D-DAY'
    return ''

# host info for codes that are new to the list
new_host = {
    'DXZ-aUgAYoA': dict(host='@__snubble.home', hostName='스너블홈☁️🫧 | 육아 • 리빙 • 홈쿡', linkType='instagram_profile',
                        url='https://www.instagram.com/__snubble.home/',
                        note='12/8(화) 오픈해 12/11(금)까지 진행하는 컨트리세이브 360 칫솔 공구입니다. 09now 비로그인 화면의 진행자 아이디는 변조값이라, 같은 표시 이름·프로필 이미지를 쓰는 닥터데디스 치약 공구가 맘캘린더에 __snubble.home으로 등재된 것을 근거로 스너블홈 계정(@__snubble.home) 프로필에 연결했습니다. 게시물은 특정하지 못했습니다.'),
    'DXxOn0pEyIJ': dict(host='@__snubble.home', hostName='스너블홈☁️🫧 | 육아 • 리빙 • 홈쿡', linkType='instagram_profile',
                        url='https://www.instagram.com/__snubble.home/',
                        note='12/9(수) 오픈해 12/12(토)까지 진행하는 닥터데디스 어린이 치약 공구입니다. 진행자 스너블홈(@__snubble.home)은 맘캘린더 12/9~12/12 일정에서 확인했고, 게시물은 특정하지 못해 프로필로 연결했습니다.'),
    'DWbjM3VkScJ': dict(host='@yoki_momtip', hostName='요기맘 | 경험 기반 육아 기미상궁', linkType='instagram_profile',
                        url='https://www.instagram.com/yoki_momtip/',
                        note='12/9(수) 오픈해 12/11(금)까지 진행하는 하츠 티오람 미니 플러스 복합환풍기 공구입니다. 진행자 요기맘의 계정(@yoki_momtip)은 인공·82마켓 셀러 페이지에서 확인했고, 게시물은 특정하지 못해 프로필로 연결했습니다.'),
    'DX2PWRuA8K4': dict(host='@jelly_ddori', hostName='젤리또리 l 지혜 l 유나유준맘', linkType='instagram_profile',
                        url='https://www.instagram.com/jelly_ddori/',
                        note='12/8(화) 오픈해 오늘(12/10) 마감하는 키즈네임 네임스티커 공구입니다. 진행자 젤리또리 계정(@jelly_ddori)은 공구팡팡 셀러 페이지에서 확인했고, 게시물은 특정하지 못해 프로필로 연결했습니다.'),
    'DWJ0p69k_Me': dict(host='@todayharu_mom', hostName='하루맘 | 육아꿀팁꿀템•베이비마사지•아기랑여행', linkType='instagram_profile',
                        url='https://www.instagram.com/todayharu_mom/',
                        note='12/8(화) 오픈해 오늘(12/10) 마감하는 마루별 프리미엄 아기병풍 공구입니다. 맘캘린더에 하루맘의 12/8~12/11 마루별 병풍+세이펜 공구로 등재돼 있고, 이번 회차 게시물은 특정하지 못해 진행자 프로필로 연결했습니다.'),
    'DXf5lrNkvoA': dict(host='', hostName='랜선말마니 단단 l 검색 줄이는 효율육아', linkType='09now', url='',
                        note='12/9(수) 오픈한 에디슨 골라담기 공구입니다. 진행자(랜선말마니 단단)의 인스타그램 계정을 확인하지 못해 09now 상품 상세로 연결했습니다.'),
    'DXwMlhLEX4Y': dict(host='@haune_always', hostName='하유네 ꔚ yumi Sim🍀', linkType='instagram_profile',
                        url='https://www.instagram.com/haune_always/',
                        note='12/7(월) 오픈해 12/14(월) 오전 11시까지 진행하는 생딸기 수제 모찌 공구입니다. 하유네(@haune_always) 계정 프로필로 연결했고, 이번 회차 게시물은 특정하지 못했습니다.'),
    'DX5TPTtkY0Y': dict(host='@haune_always', hostName='하유네 ꔚ yumi Sim🍀', linkType='instagram_profile',
                        url='https://www.instagram.com/haune_always/'),
    'DWj_88wFzg0': dict(host='@yunu_uno', hostName='유누유노맘 | 육아 큐레이터 | 윤선혜 🎀', linkType='instagram_profile',
                        url='https://www.instagram.com/yunu_uno/',
                        note='12/9(수) 오픈한 시크라인 호텔수건 공구입니다. 유누유노맘(@yunu_uno)의 인포크링크에 시크라인 호텔수건 구매 링크가 있고 공구모아 12/9 일정에도 유누유노맘으로 등재돼 있어 프로필로 연결했습니다. 게시물은 특정하지 못했습니다.'),
}
summary_fix = {
    'DX5TPTtkY0Y': '규조토 발매트 공구, 71% 할인 2,900원(정가 9,900원, 1개만 사도 무료배송)',
    'DXxOn0pEyIJ': '닥터데디스 어린이 치약 공구, 43% 할인 13,800원(정가 24,000원)',
    'DWbjM3VkScJ': '하츠 티오람 미니 플러스 복합환풍기(온풍·냄새차단·제습·바디드라이) 공구, 40% 할인 149,000원(정가 250,000원)',
    'DX2PWRuA8K4': '키즈네임 네임스티커·의류스티커·엠보스티커 공구, 4,900원',
    'DWJ0p69k_Me': '마루별 열고닫고 프리미엄 아기병풍 + 세이펜 5종 사은품 공구, 36% 할인 59,000원(정가 92,000원)',
    'DXf5lrNkvoA': '에디슨 골라담기 공구, 55% 할인 5,900원(정가 13,000원)',
    'DXwMlhLEX4Y': '생딸기 수제 모찌 공구, 30% 할인 16,900원(정가 24,000원)',
    'DWj_88wFzg0': '시크라인 호텔수건(개당 3천원대) 공구, 34% 할인 39,900원(정가 60,000원)',
}
# links verified by opening the Instagram post this morning
post_fix = {
    'DX5TPTtkY0Y': ('https://www.instagram.com/reel/DgrvfbiuBjg/',
                    '12/9(수) 오픈한 규조토 발매트 공구입니다. 하유네(@haune_always)의 12/8 저녁 게시물(1개 2,900원·무료배송, 욕실·주방·현관 포인트 매트)을 직접 열어 이번 공구 게시물임을 확인했습니다.'),
    'DXWooqUDkCy': ('https://www.instagram.com/p/DgtYn8_Gn2Q/',
                    '12/7~12/14 모두의푸드 야채·사골·멸치·해물 육수 공구입니다. 하유네(@haune_always)의 12/9 저녁 "모두의육수 공구오픈" 게시물을 직접 열어 확인했습니다(4만 원 이상 무료배송).'),
}

items = []
rank = 0
for src, source_rank in ((main, '인기순'), (fill, '식품 인기순'), (fill, '생활용품 인기순')):
    pass

seq = [(r, '인기순') for r in main] + [(r, '식품 인기순') for r in fill[:8]] + [(r, '생활용품 인기순') for r in fill[8:]]
assert len(seq) == 50

diffs = []
for r, source_rank in seq:
    rank += 1
    code = r['code']
    o = old.get(code, {})
    start, end = dates(r['period'])
    status = status_of(start, end, r['deadline'])
    prices = r['prices'].split('/')
    orig, price = (num(prices[0]), num(prices[1])) if len(prices) > 1 else (None, num(prices[0]))
    disc = num(r['disc']) if r['disc'] else None
    image = r['poster'].replace('_thumbnail.webp', '.jpg')
    item = dict(o) if o else {}
    item['id'] = o.get('id') or f'gg-new-20261210-{rank}'
    item['title'] = o.get('title') or r['title']
    item['host'] = o.get('host', '')
    item['hostName'] = o.get('hostName', '')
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
    item['dDay'] = dday(r['deadline'])
    if code in new_host:
        item.update(new_host[code])
    if code in post_fix:
        item['url'], item['note'] = post_fix[code]
        item['linkType'] = 'instagram_post'
    if not item.get('url'):
        item['linkType'] = '09now'
        item['url'] = item['refUrl']
    if code in summary_fix:
        item['summary'] = summary_fix[code]
    if not item.get('summary'):
        item['summary'] = item['title']
    item.setdefault('note', '')
    if o and o.get('period') != r['period'] and code not in new_host and code not in post_fix:
        keep = '같은 상품의 직전 공구 게시물' if item.get('linkType') == 'instagram_post' else '진행자 인스타그램 프로필'
        item['note'] = f"{o['period']} 회차가 {r['period']} 새 회차로 이어져 기간을 오늘 값으로 맞췄습니다. 새 회차 게시물은 아직 확인되지 않아 {keep}로 연결했습니다."
    items.append(item)
    if o and (o.get('period') != r['period'] or o.get('price') != price or o.get('discount') != disc):
        diffs.append((rank, code, o.get('period'), r['period'], o.get('price'), price, o.get('originalPrice'), orig, o.get('discount'), disc))

json.dump({'gonggu': items}, open(BASE + '/_built.json', 'w'), ensure_ascii=False, indent=1)
print('built', len(items))
print('status', Counter(i['status'] for i in items))
print('link', Counter(i['linkType'] for i in items))
print('sourceRank', Counter(i['sourceRank'] for i in items))
print('missing host:', [(i['rank'], i['code'], i['hostName']) for i in items if not i['host']])
print('--- changed items vs yesterday ---')
for d in diffs:
    print(d)
print('--- no-note items:', [i['code'] for i in items if not i['note']])
print('--- old codes dropped:')
for c in old:
    if c not in {i['code'] for i in items}:
        print(' ', c, old[c]['title'][:30], old[c]['endDate'], old[c]['status'])
