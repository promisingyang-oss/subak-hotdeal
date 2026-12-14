import json, re, datetime

TODAY = datetime.date(2026, 12, 15)
NOW = datetime.datetime.now()
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

d = json.load(open('subak-hotdeal/deals.json', encoding='utf-8'))
old = {x['code']: x for x in d['gonggu']}

EXT21 = {'startDate': '2026-12-14', 'endDate': '2026-12-21', 'period': '12/14(월) ~ 12/21(월) 까지'}
ext_codes = {'DWe8gSUEVak', 'DWV7-xAkSZY', 'DWTwcfkktxt', 'DWaLXmTjxjm', 'DWLOhG3jQji',
             'DWJ1zNcSZi_', 'DXboSc4Fa0t', 'DX5TNtzkTNs', 'DXGUL0oj8qU', 'DXVm2vCilRW',
             'DWNoaHGDa6N', 'DWYVMP7AfyB', 'DX0iqhwE5re', 'DWqS2f6JpO2', 'DXiuLESkA9k',
             'DXEkfoMEWPB'}

# 09now 인기순 목록(오늘 브라우저 확인) -> rank order
main = []
for line in open('subak-hotdeal/work/gg1215/raw_main15.txt', encoding='utf-8').read().strip().split('\n'):
    p = line.split('|')
    main.append(dict(code=p[0], badge=p[1], orig=None if p[2] == '-' else int(p[2]),
                     disc=None if p[3] == '-' else int(p[3]), price=int(p[4]),
                     title=p[5], hostName=p[6]))
assert len(main) == 40, len(main)

# 오늘 진행/예정 상황이 브라우저 DOM에서 확인된 값 (period/status 변화 반영)
ops = {
    # code: (startDate, endDate, period, category, parentCategory)
    'DW-RqMzDg0f': ('2026-12-14', '2026-12-18', '12/14(월) ~ 12/18(금) 까지', '어린이건강', '건강'),
    'DXlKCVUEYQN': ('2026-12-14', '2026-12-16', '12/14(월) 오전 10시 ~ 12/16(수) 까지', '유아동', '유아동'),
    'DXD_AJgAEQT': ('2026-12-14', '2026-12-16', '12/14(월) 오전 10시 ~ 12/16(수) 까지', '유아도서', '유아동'),
    'DWE1rjtG8KZ': ('2026-12-14', '2026-12-16', '12/14(월) ~ 12/16(수) 까지', '주방용품', '주방용품'),
    'DXwzO5UDr1z': ('2026-12-14', '2026-12-17', '12/14(월) 밤 9시 ~ 12/17(목) 까지', '냄비/프라이팬', '주방용품'),
    'DX3Tb4xC3fp': ('2026-12-09', '2026-12-16', '12/9(수) ~ 12/16(수) 까지', '유아동', '유아동'),
    'DXmJHsGFYbD': ('2026-12-14', '2026-12-15', '12/14(월) ~ 12/15(화) 까지', '유아용품', '유아동'),
    'DXHi392iXkQ': ('2026-12-14', '2026-12-21', '12/14(월) ~ 12/21(월) 까지', '신선식품', '식품'),
    'DXEReZ5Ee6a': ('2026-12-13', '2026-12-15', '12/13(일) ~ 12/15(화) 까지', '유아동', '유아동'),
}

# 같은 상품이 09now에서 새 코드로 다시 열린 경우 (찜목록 id는 이어받는다)
PRODUCT_ALIAS = {'DXEReZ5Ee6a': 'DXaOndGjdA-'}

NEW = {
    'DXmJHsGFYbD': dict(host='@jelly_ddori', hostName='젤리또리 l 지혜 l 유나유준맘',
                        image='https://hit.09now.com/instagram/DXmJHsGFYbD/carousel/0mb_high.webp'),
    'DW-RqMzDg0f': dict(host='@mukizm', hostName='무끼 | 육아·먹거리·자기관리',
                        image='https://hit.09now.com/instagram/DW-RqMzDg0f/carousel/0bz_high.webp'),
    'DXlKCVUEYQN': dict(host='@hazzang_tips', hostName='하짱네🏡 | 꿀팁 • 육아살림템 | 김지수',
                        image='https://hit.09now.com/instagram/DXlKCVUEYQN/carousel/023_high.webp'),
    'DXD_AJgAEQT': dict(host='@jelly_ddori', hostName='젤리또리 l 지혜 l 유나유준맘',
                        image='https://hit.09now.com/instagram/DXD_AJgAEQT/poster/5b2pmxfept_high.webp'),
    'DWE1rjtG8KZ': dict(host='@hadamzzang', hostName='하담이네 | 엄마가 고른 육아·살림 PICK',
                        image='https://hit.09now.com/instagram/DWE1rjtG8KZ/poster/0lxp995y20_high.webp'),
    'DXwzO5UDr1z': dict(host='@jjeopdaejang', hostName='쩝대장ㅣ라면레시피 간식추천 초간단레시피',
                        image='https://hit.09now.com/instagram/DXwzO5UDr1z/poster/07xic9ekax_high.webp'),
    'DX3Tb4xC3fp': dict(host='@yunu_uno', hostName='유누유노맘 | 육아 큐레이터 | 윤선혜 🎀',
                        image='https://hit.09now.com/instagram/DX3Tb4xC3fp/carousel/02q_high.webp'),
    'DXHi392iXkQ': dict(host='@bbangsori', hostName='빵소리ㅣ신상, 신메뉴 리뷰ㅣ여수 현지인 정보',
                        image='https://hit.09now.com/instagram/DXHi392iXkQ/carousel/0fm_high.webp'),
    'DXEReZ5Ee6a': dict(host='@mukizm', hostName='무끼 | 육아·먹거리·자기관리',
                        image='https://hit.09now.com/instagram/DXEReZ5Ee6a/carousel/0cj_high.webp'),
}

# 식품 인기순에서 이어 붙이는 10건 (인기순 목록과 겹치지 않는 순서 그대로)
fill = ['DX0iqhwE5re', 'DXEkfoMEWPB', 'DXwMlhLEX4Y', 'DXWooqUDkCy', 'DXHi392iXkQ',
        'DWqS2f6JpO2', 'DXI3wu_jmVi', 'DXbnaMxDGnd', 'DWlV42OkjWJ', 'DXiuLESkA9k']
FILLINFO = {'DXHi392iXkQ': dict(title='난각번호 1번란 오복란', badge='마감 6일전', orig=None, disc=None, price=7900)}


def dday(start, end):
    if start > TODAY:
        n = (start - TODAY).days
        return '오픈예정', f'오픈 {n}일전', f'오픈 D-{n}'
    if end == TODAY:
        return '오늘마감', '오늘마감', 'D-DAY'
    n = (end - TODAY).days
    return '진행중', f'마감 {n}일전', f'D-{n}'


def money(n):
    return f'{n:,}원'


items = []
newcnt = 0
for src, sourceRank in ([(m, None) for m in main] + [({'code': c}, '식품 인기순') for c in fill]):
    code = src['code']
    base = old.get(code) or old.get(PRODUCT_ALIAS.get(code, ''))
    it = dict(base) if base else None
    m = next((x for x in main if x['code'] == code), None)

    if it is not None and code in PRODUCT_ALIAS:
        n = NEW[code]
        it.update(code=code, host=n['host'], hostName=n['hostName'], image=n['image'],
                  url=f"https://www.instagram.com/{n['host'].lstrip('@')}/", linkType='instagram_profile',
                  buyUrl=f'https://www.09now.com/go/{code}', refUrl=f'https://www.09now.com/dp/{code}')

    if it is None:
        newcnt += 1
        n = NEW[code]
        st, ed, period, cat, pcat = ops[code]
        f = m or FILLINFO[code]
        price = f['price']
        it = dict(id=f'gg-new-20261215-{newcnt}', title=f['title'] or code, host=n['host'],
                  hostName=n['hostName'], category=cat, parentCategory=pcat, price=price,
                  priceText=money(price), originalPrice=f.get('orig'),
                  discount=f.get('disc'), period=period, status='진행중',
                  startDate=st, endDate=ed, image=n['image'],
                  url=f"https://www.instagram.com/{n['host'].lstrip('@')}/",
                  buyUrl=f'https://www.09now.com/go/{code}', refUrl=f'https://www.09now.com/dp/{code}',
                  linkType='instagram_profile', summary='', note='', checked=CHECKED, rank=0,
                  code=code, sourceRank=sourceRank or '인기순', deadline='', dDay='')
    else:
        it['rank'] = 0
        if sourceRank:
            it['sourceRank'] = sourceRank
        if m:
            it['title'] = m['title']
            it['price'] = m['price']
            it['priceText'] = money(m['price'])
            it['originalPrice'] = m['orig']
            it['discount'] = m['disc']

    # 기간 갱신
    if code in ops and code not in NEW:
        st, ed, period, cat, pcat = ops[code]
        it.update(startDate=st, endDate=ed, period=period, category=cat, parentCategory=pcat)
    elif code in ext_codes:
        it.update(EXT21)
    elif code in NEW:
        pass
    else:
        st, ed, period = it['startDate'], it['endDate'], it['period']

    start = datetime.date.fromisoformat(it['startDate'])
    end = datetime.date.fromisoformat(it['endDate'])
    status, deadline, dd = dday(start, end)
    it['status'] = status
    it['deadline'] = deadline
    it['dDay'] = dd
    it['checked'] = CHECKED

    # note 정리
    lt = it.get('linkType')
    linknote = {
        'instagram_post': '공구 오픈을 알리는 진행자 인스타그램 게시물로 연결했습니다.',
        'instagram_profile': '진행자 인스타그램 프로필로 연결했습니다.',
        '09now': '진행자 인스타그램 계정을 확인하지 못해 09now 상세 페이지로 연결했습니다.',
    }[lt]
    verb = {'진행중': '진행 중인', '오늘마감': '오늘 마감인', '오픈예정': '오픈 예정인'}[status]
    if base and base.get('note'):
        note = base['note']
        if base.get('period') and base['period'] != it['period']:
            note = note.replace(base['period'], it['period'])
        for v in ('진행 중인', '오늘 마감인', '오픈 예정인'):
            note = note.replace(f'{v} 공구입니다', f'{verb} 공구입니다')
        it['note'] = note
    else:
        it['note'] = f"{it['period']} {verb} 공구입니다. {linknote}"

    # summary 보정
    if not it.get('summary'):
        if it.get('discount') and it.get('originalPrice'):
            it['summary'] = f"{it['title']} 공구, {it['discount']}% 할인 {money(it['price'])}(정가 {money(it['originalPrice'])})"
        else:
            it['summary'] = f"{it['title']} 공구, {money(it['price'])}"

    items.append(it)

for i, it in enumerate(items, 1):
    it['rank'] = i

# 오늘 목록에서 빠진 어제 항목
today_codes = {it['code'] for it in items}
dropped = [x for x in d['gonggu'] if x['code'] not in today_codes]

cnt = {}
for it in items:
    cnt[it['status']] = cnt.get(it['status'], 0) + 1
lt_cnt = {}
for it in items:
    lt_cnt[it['linkType']] = lt_cnt.get(it['linkType'], 0) + 1

note = (
    "지금하는공구(09now.com) '지금 뜨는 공구' 인기순 40건(2026-12-15 07시 기준 웹 인기순 목록이 40위에서 끝나 "
    "'더 많은 공구는 휴대폰 앱에서 확인하세요'로 안내됩니다)에, 인기순과 겹치지 않는 식품 인기순 10건을 이어 붙여 "
    "오늘 실제 브라우저로 09now 목록·상세를 확인한 50건입니다. "
    f"오늘(12/15 화) 기준 진행중 {cnt.get('진행중',0)}건·오늘 마감 {cnt.get('오늘마감',0)}건·오픈 예정 {cnt.get('오픈예정',0)}건입니다. "
    "12/14 목록에서 어제(12/14) 끝난 맥씽크 마인크래프트 자석큐브블럭과 인기순에서 밀린 7건을 빼고(8건), "
    "새로 든 8건(라비킷 커들업 유아베개·파파허그 유아용 마스크·두두스토리 그림자극장·두배로 스티커북·퍼기 무연마 설거지통·락앤락 데켓 쿡플레이트·뉴이 휴대용부스터·난각번호 1번란 오복란)을 넣었습니다. "
    "베리네이처 한우 & 돼지고기는 같은 상품이 09now에서 새 공구 코드로 다시 올라와 그대로 이어받았습니다. "
    "09now가 12/16 마감으로 표시하던 공구 16건은 상세 페이지에서 기간이 12/14~12/21로 연장된 것을 확인해(10건 직접 확인, 나머지는 같은 진행자·같은 기간) 반영했습니다. "
    f"카드 링크는 인스타그램 게시물 {lt_cnt.get('instagram_post',0)}건, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 보내는 {lt_cnt.get('instagram_profile',0)}건, "
    f"진행자 계정을 확인하지 못해 09now 상세로 보내는 {lt_cnt.get('09now',0)}건(에디슨 골라담기·배라맛 뉴치트 쉐이크)입니다. "
    "이번 수집도 인스타그램이 비로그인 접속을 로그인 화면으로 넘겨 오픈 게시물 직링크를 새로 확인하지는 못했고, "
    "새로 든 공구의 진행자 계정은 모아드·공구팡팡·인포크링크 기록과 09now 진행자명을 대조해 확인했습니다(하담이네 @hadamzzang·쩝대장 @jjeopdaejang·빵소리 @bbangsori). "
    "같은 상품이라도 옵션·수량에 따라 실제 결제가가 달라질 수 있으며, 가격·할인율·기간은 09now 표시값 그대로입니다."
)

draft = {'gongguUpdatedAt': STAMP, 'gongguLinkCheckedAt': STAMP, 'gongguNote': note, 'gonggu': items}
json.dump(draft, open('subak-hotdeal/work/draft_gonggu.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('items', len(items), 'new', newcnt, 'status', cnt, 'links', lt_cnt)
print('dropped', len(dropped), [x['title'][:20] for x in dropped])
for it in items:
    print(it['rank'], it['code'], it['status'], it['dDay'], it['endDate'], it['period'][:28], it['price'], it['linkType'])
