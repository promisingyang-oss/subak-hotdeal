import json, os, re

W = '/workspace/subak-hotdeal/work/20261218-1105'
path = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(path, encoding='utf-8'))
STAMP = '2026-12-18 11:10'
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

# --- 1) deals: 25건(오늘의집 24 + G마켓 1) checked 갱신 ---
n_up = 0
for x in d['deals']:
    if x.get('checked') != '2026-12-18 07:12':
        continue
    if x['source'] == '오늘의집':
        v = ver.get(x['id'])
        assert v and v['price'], (x['id'], v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'] and reg == x.get('was'), (x['id'], live, reg, x['price'], x.get('was'))
        assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
        disc = round((reg - live) / reg * 100) if reg else x['disc']
        x['sourceNote'] += (' · 12/18 11:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·품절 아님·구매 가능'
                            '·후기 %s) → 유지') % (format(live, ','), format(reg, ','), disc, v['rev'])
        x['checked'] = STAMP
        n_up += 1
    elif x['source'] == 'G마켓':
        x['sourceNote'] += (' · 12/18 11:10 재확인(G마켓 20,400원 쿠폰가·기존가 27,900원(26%) 유지·무료배송(CJ택배)'
                            '·12/22(화) 출발 예정·12/23(수)까지 도착 99%·구매하기 활성) → 유지')
        x['checked'] = STAMP
        n_up += 1
print('deals updated', n_up)

# --- 2) lives: 시작 지난 방송 제거 ---
NOW = ('2026-12-18', '11:10')
before = len(d['lives'])
removed = []
keep = []
for l in d['lives']:
    if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1]):
        removed.append((l['date'], l['time'], l['platform'], l['title'][:40]))
        continue
    keep.append(l)
d['lives'] = keep
print('lives removed', len(removed))
for r in removed:
    print('  -', r)

# --- 3) lives: 네이버 신규 보충 ---
new_items = [
    dict(bid='2135275', date='2026-12-20', time='20:00',
         title='[앵콜라이브]🌲홀리데이+세일🌲도노도노 국민범퍼침대+N포인트 최대 적립',
         tag='앵콜라이브 · 오늘 하루 N포인트 추가적립',
         note='도노도노 먼지제로 하이 라이트 범퍼침대(아기 범퍼침대) 520,000원 → 299,000원(42%) · 위틀스토어'),
    dict(bid='2135276', date='2026-12-20', time='21:00',
         title='[앵콜라이브]🌲홀리데이+세일🌲하베브릭스 국민장난감 체육관부터 큐브까지',
         tag='앵콜라이브 · 크리스마스 장난감 핫딜🎁',
         note='하베브릭스 감각발달 아기장난감 3종세트(6in1 변신큐브+회전 링쌓기+토끼 핸드폰) 106,000원 → 75,000원(29%) · 위틀스토어'),
    dict(bid='2088116', date='2026-12-21', time='11:00',
         title='🎄~66% 멤버십데이X홀리데이🎄크리스마스 전 마지막 그림자극장 라이브',
         tag='멤버십데이 추가적립 · 최대 66%',
         note='두두 그림자극장 무빙 기본세트(그림자동화 20편) 300,000원 → 240,000원(20%) · 두두스토리몰'),
    dict(bid='2090009', date='2026-12-21', time='11:00',
         title='[엘프레리x홀리데이] 12팩 사면 7천원 바로 빠짐! 산타도 놀람🎅',
         tag='오늘만 드리는 혜택 · 12팩 사면 7천원',
         note='엘프레리 사계절 팬티형 낮기저귀 에어필(중형~점보형) 12팩 240,000원 → 104,900원(56%) · 쁘띠엘린'),
    dict(bid='2090494', date='2026-12-21', time='15:00',
         title='[폴레드] 허그베어 크리스마스🎅올해 마지막 혜택!',
         tag='허그베어 크리스마스 · 올해 마지막 혜택',
         note='폴레드 허그베어 뉴본 시즌2 신생아 아기비데(세면대형) 139,000원 → 89,900원(35%) · 폴레드'),
    dict(bid='2133659', date='2026-12-21', time='20:00',
         title='[폴레드데이 앵콜] 픽셀 젖병소독기, 올해 마지막 최대 혜택 LIVE!',
         tag='폴레드데이 앵콜 · 올해 마지막',
         note='폴레드 픽셀 플러스 가로형 젖병소독기(UV-C LED) 425,000원 → 378,000원(11%) · 폴레드'),
    dict(bid='2136031', date='2026-12-23', time='10:00',
         title='[국민스티커북]야물야물 첫 왕관심 스티커북 초핫딜 / 워크시트 증정',
         tag='워크시트 증정 · 초핫딜',
         note='야물야물 첫 왕관심 스티커북(한글·영어 투명스티커 각 10장) 90,000원 → 72,000원(20%) · 세이펜 호환 · 스타영'),
    dict(bid='2090359', date='2026-12-23', time='11:00',
         title='[폴레드] 허그베어 크리스마스 앵콜🎅올해 마지막 혜택!',
         tag='허그베어 크리스마스 앵콜',
         note='폴레드 허그베어 뉴본 시즌2 신생아 아기비데(세면대형) 139,000원 → 89,900원(35%) · 폴레드'),
    dict(bid='2121205', date='2026-12-23', time='11:00',
         title='[판매왕정경미] 하이도도＆리딩게이트 영어독서 월５천원 득템 LIVE',
         tag='전원 사은품 · 1개월·디저트 증정',
         note='리딩게이트 프로그램 12개월 이용권(온라인 영어독서·유아영어교구) 432,000원 → 280,000원(35%) · 리딩게이트'),
    dict(bid='2135316', date='2026-12-23', time='11:00',
         title='[국민책]야물야물그림책 200% 활용법 / 핫딜 단3시간+사은품증정',
         tag='핫딜 단 3시간 · 사은품 증정',
         note='야물야물 그림책 20권(세이펜 호환·영아다중지능책) 110,000원 → 99,000원(10%) · 스타영'),
]

nvd = json.load(open(W + '/live/nv_timeline_1105.json', encoding='utf-8'))
api = {}
for k, v in nvd.items():
    for it in v:
        b = it.get('broadcast') or {}
        api[str(b.get('id'))] = it

have_url = set(l['url'] for l in d['lives'])
have_title = set((l['date'], l['time'], l['title']) for l in d['lives'])
added = 0
nextn = {}
for it in new_items:
    b = (api[it['bid']].get('broadcast') or {})
    # API와 대조(일시·제목 일치 확인)
    assert b['expectedStartDate'][:16] == it['date'] + 'T' + it['time'], (it['bid'], b['expectedStartDate'])
    assert b['title'].strip() == it['title'].strip(), (it['bid'], b['title'])
    url = 'https://shoppinglive.naver.com/livebridge/' + it['bid']
    if url in have_url or (it['date'], it['time'], it['title']) in have_title:
        print('skip dup', it['bid']); continue
    img = b.get('standByImage') or (it.get('bridge') or {}).get('backgroundImageUrl') or ''
    if img and '?' not in img:
        img += '?type=w600_q90'
    key = it['date'].replace('-', '')
    n = nextn.get(key, 0) + 1
    while True:
        lid = 'lv-%s-%s-%d' % (key, it['time'].replace(':', ''), n)
        if not any(l['id'] == lid for l in d['lives']):
            break
        n += 1
    nextn[key] = n
    d['lives'].append(dict(id=lid, date=it['date'], time=it['time'], platform='네이버 쇼핑라이브',
                           title=it['title'], tag=it['tag'], note=it['note'], url=url, image=img))
    have_url.add(url)
    added += 1
print('lives added', added)

d['lives'].sort(key=lambda l: (l['date'], l['time'], l['platform']))
d['updatedAt'] = '2026-12-18T11:10:00+09:00'
json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total deals', len(d['deals']), 'lives', len(d['lives']))
