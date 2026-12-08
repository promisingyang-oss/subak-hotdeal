import re, json, os

BASE='work/gg1209'
popular40 = """DXNrHw7DfzY DXMe71Egd3a DWEz6n7k3Wp DWe8gSUEVak DWTwcfkktxt DWV7-xAkSZY DXZ-aUgAYoA DX3UjTcEh5N DWBKRrlCuXX DW7bopGgZO9 DXA4RWFi6Fh DWLOhG3jQji DX8MVo0y6sA DWWrvmBDa0M DX7ry5bkj2a DWaLXmTjxjm DXe3mbVGTbJ DWEYn07k1vh DXdijL3kOpE DXYdRk5E6fP DXboSc4Fa0t DWdFwthjWX4 DWJ1zNcSZi_ DXpa_eZP4aB DXqiEt9k_5J DXW8XjoA14i DXTUM2IAKVw DXs_c2zDaki DXGUL0oj8qU DW3KitBk1rJ DXVm2vCilRW DWJX5qPj2Cf DXWekgLA9Ct DX5TNtzkTNs DXaXukSEhPX DXdmCjlHfHp DXi3wftkz94 DWYp-DjjkhQ DX5Sb5FBCx- DWNoaHGDa6N""".split()
fill10 = """DXcEeCmEvKy DX0iqhwE5re DXEkfoMEWPB DXI3wu_jmVi DWqS2f6JpO2 DXWooqUDkCy DXiuLESkA9k DWYVMP7AfyB DXP7aPki_MT DWdXhY-xfhp""".split()
order = popular40 + fill10
assert len(order)==50 and len(set(order))==50

def parse(code):
    h=open(os.path.join(BASE, code+'.html'), encoding='utf-8').read()
    per=re.findall(r'class="text-sm font-medium text-\[#555555\]">([^<]+)<',h)[0]
    price=re.findall(r'text-\[18px\] font-extrabold tracking-tight text-\[#111111\]">([^<]+)<',h)
    orig=re.findall(r'line-through">([^<]+)<',h)
    disc=re.findall(r'text-\[17px\] font-extrabold tracking-tight text-\[#e11d48\]">([^<]+)<',h)
    img=re.search(r'og:image" content="([^"]+)"',h)
    i=h.find('찜하기'); seg=h[max(0,i-1600):i]
    m=re.search(r'>\s*(\d+시간뒤 마감|\d+분뒤 마감|오늘마감!?|마감 \d+일전|오픈 \d+일전)\s*</span>\s*<span[^>]*>(?:\s*<span[^>]*></span>\s*)?([가-힣/]+)\s*</span>',seg,re.S)
    label, cat = (m.group(1), m.group(2)) if m else ('','')
    def num(s):
        return int(re.sub(r'[^0-9]','',s)) if s else None
    d1=re.match(r'(\d+)/(\d+)', per)
    d2=re.findall(r'~ (\d+)/(\d+)', per)
    start=f"2026-{int(d1.group(1)):02d}-{int(d1.group(2)):02d}"
    end=f"2026-{int(d2[0][0]):02d}-{int(d2[0][1]):02d}" if d2 else start
    return dict(period=per, price=num(price[0]) if price else None, priceText=price[0] if price else '',
                originalPrice=num(orig[0]) if orig else None, originalText=orig[0] if orig else '',
                discount=num(disc[0]) if disc else None, image=img.group(1) if img else '',
                label=label.replace('!',''), category=cat, startDate=start, endDate=end)

data={c:parse(c) for c in order}

def status_of(d):
    lab=d['label']
    if lab.startswith('오픈'): return '오픈예정'
    if lab.startswith('오늘마감') or lab.endswith('시간뒤 마감') or lab.endswith('분뒤 마감'): return '오늘마감'
    if d['endDate']=='2026-12-09': return '오늘마감'
    if d['startDate']>'2026-12-09': return '오픈예정'
    return '진행중'

def dday(d):
    lab=d['label']
    m=re.match(r'(마감|오픈) (\d+)일전', lab)
    if m: return ('D-' if m.group(1)=='마감' else '오픈 D-')+m.group(2)
    if lab.startswith('오늘마감') or '마감' in lab and ('시간' in lab or '분' in lab): return 'D-DAY'
    return ''

parent_map={'유아동':'유아동','유아도서':'유아동','완구/교구':'유아동','베이비패션':'유아동','유아용품':'유아동',
 '신발':'패션/잡화','여성의류':'패션/잡화','홈웨어':'패션/잡화',
 '식품':'식품','신선식품':'식품','가공식품':'식품','과자/간식':'식품','음료/커피':'식품',
 '생활가전':'가전/디지털','가전/디지털':'가전/디지털','주방용품':'주방용품',
 '생활용품':'생활용품','침구':'생활용품','세탁/청소':'생활용품','홈인테리어':'홈인테리어','패브릭':'홈인테리어',
 '해외숙소':'여행/티켓','해외여행':'여행/티켓','여행/티켓':'여행/티켓'}

old={g['code']:g for g in json.load(open('deals.json'))['gonggu']}
CHECKED='2026-12-09 07:10'

new_info={
 'DXZ-aUgAYoA': dict(id='gg-new-20261209-1', title='컨트리세이브 360 칫솔', host='', hostName='', 
    summary='컨트리세이브 360 칫솔 공구, 29% 할인 19,850원(정가 27,900원)',
    note='진행자 인스타그램 아이디를 확인하지 못해 09now 상품 상세로 연결했습니다(09now 비로그인 화면의 표시 계정은 변조값).', linkType='09now'),
 'DW7bopGgZO9': dict(id='gg-new-20261209-2', title='야물야물 다중지능 단 하루 특가⭐️', host='@yunu_uno', hostName='유누유노맘 | 육아 큐레이터 | 윤선혜 🎀',
    summary='야물야물 다중지능 그림책 하루 특가 공구, 30% 할인 77,000원(정가 110,000원)',
    note='12/8 회차에 이어 12/9(수) 하루만 여는 새 회차(오전 9시 마감)입니다. 새 회차 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다.', linkType='instagram_profile'),
 'DXqiEt9k_5J': dict(id='gg-new-20261209-3', title='⭐️돌고 돌아⭐️조지루시 가습기!!', host='@hazzang_tips', hostName='하짱네🏡 | 꿀팁 • 육아살림템 | 김지수',
    summary='조지루시 가습기 X CJ 공구, 23% 할인 253,080원(정가 329,000원)',
    note='진행자 하짱네의 인스타그램 계정(@hazzang_tips)은 인포크링크·모아드에서 대조해 확인했고, 새 회차 게시물은 특정하지 못해 프로필로 연결했습니다.', linkType='instagram_profile'),
 'DXs_c2zDaki': dict(id='gg-new-20261209-4', title='뽀뽀곰인형책, 사랑해보드북', host='', hostName='랜선말마니 단단 l 검색 줄이는 효율육아',
    summary='뽀뽀곰 인형책·사랑해 보드북 공구, 44% 할인 8,400원(정가 15,000원)',
    note='진행자(랜선말마니 단단)의 인스타그램 계정을 확인하지 못해 09now 상품 상세로 연결했습니다.', linkType='09now'),
 'DXaXukSEhPX': dict(id='gg-new-20261209-5', title='아기병풍 놀이병풍 마루별 열고닫고 프리미엄병풍 +세이펜 5종사은품', host='@todayharu_mom', hostName='하루맘 | 육아꿀팁꿀템•베이비마사지•아기랑여행',
    summary='마루별 열고닫고 프리미엄 아기병풍 + 세이펜 5종 사은품 공구, 36% 할인 59,000원(정가 92,000원)',
    note='진행자 하루맘의 인스타그램 계정(@todayharu_mom)은 맘캘린더 셀러 페이지에서 대조해 확인했고, 이번 회차 게시물은 특정하지 못해 프로필로 연결했습니다.', linkType='instagram_profile'),
 'DXi3wftkz94': dict(id='gg-new-20261209-6', title='르베르스핀 360 블랙프라이데이 체감가 2만원🔥', host='@yunu_uno', hostName='유누유노맘 | 육아 큐레이터 | 윤선혜 🎀',
    summary='르베르 유아 회전책장(르베르스핀 360) 공구, 50% 할인 298,000원(정가 598,000원)',
    note='12/9(수) 오픈한 새 공구로, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다.', linkType='instagram_profile'),
 'DXcEeCmEvKy': dict(id='gg-new-20261209-7', title='티바인 오르조 보리커피 공동구매｜카페인 불검출 · 최대 56% 할인', host='@yojooma', hostName='요줌마 I 스토리 요리툰',
    summary='티바인 오르조 보리커피 공구, 47% 할인 29,900원(정가 56,700원)',
    note='진행자 요줌마의 인스타그램 계정(@yojooma)은 외부 소개 자료로 대조해 확인했고, 게시물을 특정하지 못해 프로필로 연결했습니다.', linkType='instagram_profile'),
 'DWYVMP7AfyB': dict(id='gg-new-20261209-8', title='데코아르자동센서휴지통', host='@olijini_4', hostName='닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',
    summary='데코아르 자동센서 휴지통 공구, 43% 할인 39,900원(정가 69,800원)',
    note='게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다.', linkType='instagram_profile'),
 'DXP7aPki_MT': dict(id='gg-new-20261209-9', title='4만원대 사계절 모달 이불 & 3만원대 패드', host='@mipp.ju', hostName='미쁘주 · 장주혜 | 리빙 · 육아템',
    summary='사계절 모달 이불·패드 공구, 60% 할인 39,800원(정가 99,800원)',
    note='게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다.', linkType='instagram_profile'),
}

out=[]
for rank, code in enumerate(order, 1):
    d=data[code]; o=old.get(code, {})
    st=status_of(d)
    cat = o.get('category') or d['category']
    pcat = o.get('parentCategory') or parent_map.get(cat, cat)
    item={}
    item.update(o)
    if code in new_info:
        ni=new_info[code]
        item.update(dict(id=ni['id'], title=ni['title'], host=ni['host'], hostName=ni['hostName'],
                         summary=ni['summary'], note=ni['note'], linkType=ni['linkType']))
    item['category']=cat; item['parentCategory']=pcat
    item['price']=d['price']; item['priceText']=d['priceText']
    item['originalPrice']=d['originalPrice']; item['discount']=d['discount']
    item['period']=d['period']; item['status']=st
    item['startDate']=d['startDate']; item['endDate']=d['endDate']
    item['image']=d['image']
    item['code']=code
    item['rank']=rank
    item['sourceRank']='인기순' if rank<=40 else ('식품 인기순' if order.index(code)<=46 else '생활용품 인기순')
    item['deadline']=d['label']; item['dDay']=dday(d); item['checked']=CHECKED
    item['refUrl']=f'https://www.09now.com/dp/{code}'
    item['buyUrl']=f'https://www.09now.com/go/{code}'
    if item.get('linkType')=='instagram_profile' and not item.get('url'):
        item['url']=f"https://www.instagram.com/{item['host'].lstrip('@')}/"
    if not item.get('url'):
        item['linkType']='09now'
        item['url']=item['refUrl']
    out.append(item)

# summary price sanity check for retained items
diffs=[]
for it in out:
    o=old.get(it['code'])
    if o and (o['price']!=it['price'] or o['originalPrice']!=it['originalPrice'] or o['discount']!=it['discount']):
        diffs.append((it['code'], o['price'], it['price'], o['originalPrice'], it['originalPrice'], o['discount'], it['discount'], it['summary']))

note_fix={
 'DXMe71Egd3a':'12/8(화)부터 12/15(화)까지 새 회차로 이어졌고, 새 회차 게시물은 아직 확인되지 않아 같은 상품의 직전 공구 게시물로 연결했습니다.',
 'DXTUM2IAKVw':'12/8(화) 오전 11시부터 12/15(화) 밤 11시까지 새 회차로 이어졌고, 새 회차 게시물은 아직 확인되지 않아 같은 상품의 직전 공구 게시물로 연결했습니다.',
 'DXA4RWFi6Fh':'12/8(화) 오전 11시에 오픈해 12/15(화)까지 진행 중입니다. 진행자 루루(@lulu_camping) 인스타그램 프로필로 연결했습니다.',
 'DX3UjTcEh5N':'12/13(일)에 오픈하는 다음 회차(12/13~12/20)라 오픈 예정으로 표시했습니다. 이번 회차 게시물은 아직 확인되지 않아 진행자 프로필로 연결했습니다.',
 'DXdijL3kOpE':'12/6(일) 오픈 회차가 12/12(토) 오전 2시까지 연장됐습니다. 진행자 빼로맘(@luv.pero) 인스타그램 프로필로 연결했습니다.',
 'DWdFwthjWX4':'오늘(12/9) 마감입니다. 새 회차 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다.',
}
for it in out:
    if it['code'] in note_fix: it['note']=note_fix[it['code']]

from collections import Counter
st=Counter(i['status'] for i in out)
lt=Counter(i['linkType'] for i in out)
print('status', dict(st)); print('link', dict(lt))
print('price diffs:'); [print(' ',x) for x in diffs]
json.dump({'gonggu':out,'_meta':{'status':dict(st),'link':dict(lt)}}, open(BASE+'/_built.json','w'), ensure_ascii=False, indent=1)
print('wrote', len(out))
