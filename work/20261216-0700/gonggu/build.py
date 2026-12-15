import json, re, datetime

TODAY = datetime.date(2026, 12, 16)
NOW = datetime.datetime.now()
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

ROOT = '/workspace/subak-hotdeal'
d = json.load(open(f'{ROOT}/deals.json', encoding='utf-8'))
old = {x['code']: x for x in d['gonggu']}

# 가족: 오늘 09now 인기순 목록(브라우저 DOM, 40건) + 식품 인기순 이어붙임(10건)
def load(fn):
    rows = []
    for line in open(fn, encoding='utf-8').read().strip().split('\n'):
        p = line.split('|')
        rows.append(dict(rank=int(p[0]), code=p[1], badge=p[2],
                         orig=None if p[3] == '-' else int(p[3]),
                         disc=None if p[4] == '-' else int(p[4]),
                         price=int(p[5]), title=p[6], hostName=p[7]))
    return rows

main = load(f'{ROOT}/work/20261216-0700/gonggu/raw_main16.txt')
assert len(main) == 40, len(main)
FILL = ['DXHi392iXkQ', 'DX0iqhwE5re', 'DXEkfoMEWPB', 'DXwMlhLEX4Y', 'DXWooqUDkCy',
        'DXI3wu_jmVi', 'DWqS2f6JpO2', 'DWlV42OkjWJ', 'DXbnaMxDGnd', 'DXiuLESkA9k']
FOOD_BADGE = {r['code']: r['badge'] for r in load(f'{ROOT}/work/20261216-0700/gonggu/raw_food16.txt')}

# 오늘 상세 페이지에서 직접 확인한 값 (start, end, period, category, parent)
DP = {
    'DXERiC4CUqQ': ('2026-12-15', '2026-12-17', '12/15(화) ~ 12/17(목) 까지', '유아용품', '유아동'),
    'DXnFpymELwq': ('2026-12-14', '2026-12-20', '12/14(월) 오전 10시 ~ 12/20(일) 까지', '유아동', '유아동'),
    'DX5sNubFwh9': ('2026-12-17', '2026-12-20', '12/17(목) ~ 12/20(일) 오전 9시 까지', '유아용품', '유아동'),
    'DXI9ijpjUnU': ('2026-12-15', '2026-12-17', '12/15(화) ~ 12/17(목) 까지', '유아동', '유아동'),
    'DXd3RaFEz6I': ('2026-12-14', '2026-12-17', '12/14(월) ~ 12/17(목) 까지', '유아용품', '유아동'),
    'DX0WYm-kxH7': ('2026-12-15', '2026-12-18', '12/15(화) ~ 12/18(금) 까지', '유아동', '유아동'),
    'DXTF8XBD2DD': ('2026-12-19', '2026-12-22', '12/19(토) ~ 12/22(화) 까지', '유아동', '유아동'),
    'DXepWn7gQzA': ('2026-12-14', '2026-12-21', '12/14(월) ~ 12/21(월) 까지', '베이비패션', '유아동'),
    # 기간이 연장·변경된 기존 공구
    'DXdOxr9kYuU': ('2026-12-15', '2026-12-20', '12/15(화) 오전 2시 ~ 12/20(일) 까지', None, None),
    'DWgpCYYJBxc': ('2026-12-15', '2026-12-22', '12/15(화) ~ 12/22(화) 까지', None, None),
    'DX3Tb4xC3fp': ('2026-12-15', '2026-12-22', '12/15(화) ~ 12/22(화) 까지', None, None),
}

# 새로 든 8건
NEW = {
    'DXERiC4CUqQ': dict(host='@jelly_ddori', hostName='젤리또리 l 지혜 l 유나유준맘',
                        image='https://hit.09now.com/instagram/DXERiC4CUqQ/poster/0ziqc13iol_high.webp'),
    'DXnFpymELwq': dict(host='@__snubble.home', hostName='스너블홈☁️🫧 | 육아 • 리빙 • 홈쿡',
                        image='https://hit.09now.com/instagram/DXnFpymELwq/carousel/5vm_high.webp'),
    'DX5sNubFwh9': dict(host='@luv.pero', hostName='빼로맘 | 임신 • 육아 꿀팁',
                        image='https://hit.09now.com/instagram/DX5sNubFwh9/poster/0og8f25kl7_high.webp'),
    'DXI9ijpjUnU': dict(host='@minimal_mom.26', hostName='미니멀맘ㅣ육아템 • 육아꿀팁 • 육아정보',
                        image='https://hit.09now.com/instagram/DXI9ijpjUnU/poster/0q3cvvea1n_high.webp'),
    'DXd3RaFEz6I': dict(host='@mybabyautumn_', hostName='가을이네𝜗ৎ',
                        image='https://hit.09now.com/instagram/DXd3RaFEz6I/carousel/0i1_high.webp'),
    'DX0WYm-kxH7': dict(host='@in_damiland', hostName='다미랜드 | 다미맘🤍 몬테소리·책육아·육아꿀팁',
                        image='https://hit.09now.com/instagram/DX0WYm-kxH7/poster/03136ngxnv_high.webp'),
    'DXTF8XBD2DD': dict(host='@silvermom.zip', hostName='실버맘 | 실속있는 육아템 추천 🤍',
                        image='https://hit.09now.com/instagram/DXTF8XBD2DD/carousel/09n_high.webp'),
    'DXepWn7gQzA': dict(host='@jun_s2_56', hostName='봄해쭈니맘👶',
                        image='https://hit.09now.com/instagram/DXepWn7gQzA/carousel/0yp_high.webp'),
}

# 오늘 목록에 남은 기존 공구의 카드 이미지(있으면 최신 썸네일로 교체)
CARD_IMG = {}
for line in open(f'{ROOT}/work/20261216-0700/gonggu/card_imgs16.txt', encoding='utf-8').read().strip().split('\n'):
    p = [s.strip() for s in line.split(' | ')]
    CARD_IMG[p[1]] = p[3].replace('_thumbnail.webp', '_high.webp')


def money(n):
    return f'{n:,}원'


def dday(start, end, badge):
    """오늘(12/16) 기준 상태·남은 기간"""
    if start > TODAY:
        n = (start - TODAY).days
        return '오픈예정', f'오픈 {n}일전', f'오픈 D-{n}'
    if start == TODAY and '오픈' in badge:
        hh = None
        m = re.search(r'오전 (\d+)시', '')
        return '오픈예정', '오늘 오픈', '오픈 D-0'
    if end == TODAY:
        return '오늘마감', '오늘마감', 'D-DAY'
    n = (end - TODAY).days
    return '진행중', f'마감 {n}일전', f'D-{n}'


items = []
newcnt = 0
for src in main + [dict(rank=None, code=c, badge=FOOD_BADGE.get(c), orig=None, disc=None, price=None, title=None, hostName=None) for c in FILL]:
    code = src['code']
    base = old.get(code)
    is_fill = src['rank'] is None

    if base is not None:
        it = dict(base)
        if src['title']:
            it['title'] = src['title']
        if src['price'] is not None:
            it['price'] = src['price']
            it['priceText'] = money(src['price'])
            it['originalPrice'] = src['orig']
            it['discount'] = src['disc']
    else:
        newcnt += 1
        n = NEW[code]
        st, ed, period, cat, pcat = DP[code]
        price = src['price']
        it = dict(id=f'gg-new-20261216-{newcnt}', title=src['title'], host=n['host'],
                  hostName=n['hostName'], category=cat, parentCategory=pcat, price=price,
                  priceText=money(price), originalPrice=src['orig'], discount=src['disc'],
                  period=period, status='', startDate=st, endDate=ed, image=n['image'],
                  url=f"https://www.instagram.com/{n['host'].lstrip('@')}/",
                  buyUrl=f'https://www.09now.com/go/{code}', refUrl=f'https://www.09now.com/dp/{code}',
                  linkType='instagram_profile', summary='', note='', checked=CHECKED, rank=0,
                  code=code, sourceRank='식품 인기순' if is_fill else '인기순', deadline='', dDay='')

    # 기간
    if code in DP and (base is not None):
        st, ed, period, cat, pcat = DP[code]
        it['startDate'], it['endDate'], it['period'] = st, ed, period
        if cat:
            it['category'], it['parentCategory'] = cat, pcat
    elif base is None:
        pass  # DP에서 이미 채움
    else:
        # 배지에서 종료일 확인(오늘 기준)
        b = src['badge'] or ''
        if b.startswith('오늘마감'):
            it['endDate'] = TODAY.isoformat()
        elif b.startswith('마감'):
            m = re.search(r'(\d+)\s*일전', b)
            if m:
                it['endDate'] = (TODAY + datetime.timedelta(days=int(m.group(1)))).isoformat()
        elif b.startswith('오픈'):
            m = re.search(r'(\d+)\s*일전', b)
            if m:
                it['startDate'] = (TODAY + datetime.timedelta(days=int(m.group(1)))).isoformat()

    st = datetime.date.fromisoformat(it['startDate'])
    ed = datetime.date.fromisoformat(it['endDate'])
    status, deadline, dd = dday(st, ed, src['badge'] or '')
    it['status'], it['deadline'], it['dDay'] = status, deadline, dd
    it['checked'] = CHECKED

    # 이미지 최신화
    if code in CARD_IMG:
        it['image'] = CARD_IMG[code]

    # note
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

    if not it.get('summary'):
        if it.get('discount') and it.get('originalPrice'):
            it['summary'] = f"{it['title']} 공구, {it['discount']}% 할인 {money(it['price'])}(정가 {money(it['originalPrice'])})"
        else:
            it['summary'] = f"{it['title']} 공구, {money(it['price'])}"

    items.append(it)

for i, it in enumerate(items, 1):
    it['rank'] = i

today_codes = {it['code'] for it in items}
dropped = [x for x in d['gonggu'] if x['code'] not in today_codes]

cnt = {}
for it in items:
    cnt[it['status']] = cnt.get(it['status'], 0) + 1
lt_cnt = {}
for it in items:
    lt_cnt[it['linkType']] = lt_cnt.get(it['linkType'], 0) + 1

note = (
    "지금하는공구(09now.com) '지금 뜨는 공구' 인기순 40건(2026-12-16 07시 기준 웹 인기순 목록이 40위에서 끝나 "
    "'더 많은 공구는 휴대폰 앱에서 확인하세요'로 안내됩니다)에, 인기순과 겹치지 않는 식품 인기순 10건을 이어 붙여 "
    "오늘 실제 브라우저로 09now 목록·상세를 확인한 50건입니다. "
    f"오늘(12/16 수) 기준 진행중 {cnt.get('진행중',0)}건·오늘 마감 {cnt.get('오늘마감',0)}건·오픈 예정 {cnt.get('오픈예정',0)}건입니다. "
    "12/15 목록에서 어제(12/15) 끝난 공구 7건(아넬라 퓨레·오키나와 여행·별똥별 야물야물그림책·에디슨 골라담기·라비킷 유아베개·슈슈 조거팬츠·베리네이처 한우)과 "
    "아직 열리지 않은 리틀홈 마켓놀이를 빼고(8건), 새로 든 8건(키즈네임 파우치·비나잇 가열식 가습기·블루래빗 골라담기·베어블리 소프트블럭·러닝리소스 똑똑한 장난감·우디푸디 주방놀이·플레이맥스 과일자르기·올유베베 밍크 고쟁이)을 넣었습니다. "
    "세이펜·UGG 호주 정품어그·뉴이 휴대용부스터는 상세 페이지에서 기간이 12/15~12/20·12/15~12/22·12/15~12/22로 연장된 것을 확인해 반영했습니다. "
    "오늘 마감 9건(스타키드 실내복·규조토 발매트·브이텍 X cj온스타일·두두스토리 그림자극장·두배로 스티커북·퍼기 설거지통·추피전집·시크라인 호텔수건·사토노유키 실큰두부) 가운데 7건은 오늘 상세 페이지에서 기간이 12/16까지인 것을 직접 확인했고, 두배로 스티커북·퍼기 설거지통은 어제 상세 확인값(12/14~12/16)과 오늘 목록 배지(오늘마감)가 일치합니다. "
    f"카드 링크는 인스타그램 게시물 {lt_cnt.get('instagram_post',0)}건, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 보내는 {lt_cnt.get('instagram_profile',0)}건, "
    f"진행자 계정을 확인하지 못해 09now 상세로 보내는 {lt_cnt.get('09now',0)}건(배라맛 뉴치트 쉐이크)입니다. "
    "새로 든 8건의 진행자 계정은 인포크링크·모아드·맘캘린더 기록과 09now 진행자명을 대조해 확인했습니다(젤리또리 @jelly_ddori·스너블홈 @__snubble.home·빼로맘 @luv.pero·미니멀맘 @minimal_mom.26·가을이네 @mybabyautumn_·다미랜드 @in_damiland·실버맘 @silvermom.zip·봄해쭈니맘 @jun_s2_56). "
    "이번 수집도 인스타그램이 비로그인 접속을 로그인 화면으로 넘겨 오픈 게시물 직링크는 새로 확인하지 못했습니다. "
    "같은 상품이라도 옵션·수량에 따라 실제 결제가가 달라질 수 있으며, 가격·할인율·기간은 09now 표시값 그대로입니다."
)

draft = {'gongguUpdatedAt': STAMP, 'gongguLinkCheckedAt': STAMP, 'gongguNote': note, 'gonggu': items}
json.dump(draft, open(f'{ROOT}/work/draft_gonggu.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('items', len(items), 'new', newcnt, 'status', cnt, 'links', lt_cnt)
print('dropped', len(dropped), [x['title'][:22] for x in dropped])
for it in items:
    print(it['rank'], it['code'], it['status'], it['dDay'], it['startDate'], it['endDate'],
          it['price'], it['linkType'], it['title'][:26])
