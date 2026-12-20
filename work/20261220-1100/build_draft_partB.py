# -*- coding: utf-8 -*-
import json, datetime, math

W = '/workspace/subak-hotdeal/work/20261220-1100'
final = json.load(open(W + '/probe/final_ids.json', encoding='utf-8'))
details = json.load(open(W + '/probe/final_details.json', encoding='utf-8'))
vc = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
ships = json.load(open(W + '/probe/ship_info.json', encoding='utf-8'))
imgs = json.load(open(W + '/probe/image_check.json', encoding='utf-8'))

# KST now
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
NOW = now.strftime('%Y-%m-%d %H:%M')
ADDED = '2026-12-20T11:10:00+09:00'

# per-product editorial metadata
# gid: (name, emoji, ages, unitLabel, unitValue, unitBase, unitWord, comp, note)
META = {
 # ---------------- 간식 11 ----------------
 '3217301': ('아이배냇 한손에 쏙 롱떡뻥 6개세트 유아과자', '🍪', ['infant', 'toddler'], '1봉당', 3360, 6, '봉', '6봉 세트',
             '한 손에 쏙 들어오는 길쭉한 떡뻥 6봉 세트. 19% 할인 20,160원, 1봉당 3,360원.'),
 '3449050': ('아넬라 유기농 아기쌀과자 롱떡뻥 6봉 (6종 택1)', '🍪', ['infant', 'toddler'], '1봉당', 2983, 6, '봉', '6봉(6종 택1)',
             '유기농 쌀로 만든 아기 롱떡뻥 6봉. 19% 할인 17,900원, 1봉당 2,983원.'),
 '3370623': ('영글어 엄마만점 설아복숭아칩 무설탕 과일칩 15g', '🍑', ['infant', 'toddler', 'kids'], '100g당', 66533, 15, 'g', '15g',
             '국내산 복숭아를 통째로 동결건조한 무설탕 과일칩. 40% 할인 9,980원.'),
 '3787703': ('왓더파머스 제로과자 20봉 골라담기 (고구마칩/감자/두부과자/옥수수/현미/카사바)', '🥨', ['toddler', 'kids', 'family'], '1봉당', 1445, 20, '봉', '20봉(6종 골라담기)',
             '기름 없이 만든 제로칩 20봉 골라담기. 44% 할인 28,900원, 1봉당 1,445원.'),
 '3791396': ('욜로부로 첨가물없는 순수 밤 100% 달달맛밤 10봉세트', '🌰', ['toddler', 'kids', 'family'], '1봉당', 1090, 10, '봉', '40g×10봉',
             '첨가물 없이 밤 100%로 만든 간편 달달맛밤 10봉. 39% 할인 10,900원, 1봉당 1,090원.'),
 '3951517': ('욜로부로 바삭 달콤 고구마 맛탕칩 10봉', '🍠', ['toddler', 'kids', 'family'], '1봉당', 1290, 10, '봉', '10봉',
             '고구마를 바삭하게 튀겨 낸 맛탕칩 10봉. 38% 할인 12,900원, 1봉당 1,290원.'),
 '3755348': ('욜로부로 길거리 리얼붕어빵 팥/슈크림 630g×2팩', '🐟', ['toddler', 'kids', 'family'], '1팩당', 9450, 2, '팩', '630g×2팩(팥/슈크림)',
             '앙금 50% 리얼 붕어빵 630g 2팩. 27% 할인 18,900원, 1팩당 9,450원.'),
 '2427580': ('산과들에 초콜릿 건빵 초코건 20봉', '🍫', ['kids', 'family'], '1봉당', 675, 20, '봉', '20봉',
             '초콜릿을 입힌 건빵 간식 20봉. 47% 할인 13,500원, 1봉당 675원. 쿠키·크래커 구매 1위.'),
 '3790219': ('소소락 저당 쑥찹쌀떡 1kg (50g×20개입)', '🍡', ['toddler', 'kids', 'family'], '100g당', 1150, 1000, 'g', '1kg(50g×20개입)',
             '국산 찹쌀과 해풍쑥으로 만든 저당 쑥찹쌀떡 1kg(20개입). 42% 할인 11,500원, 100g당 1,150원.'),
 '3399548': ('로투스 비스코프 비스킷 2P×6 93g×12개 1박스', '🍪', ['kids', 'family'], '1개당', 908, 12, '개', '93g×12개(2P×6)',
             '로투스 비스코프 비스킷 93g 12개 1박스. 82% 할인 10,900원, 1개당 908원.'),
 '4008857': ('매일유업 상하목장 유기농 어린이 고칼슘치즈 170g 60매', '🧀', ['toddler', 'kids'], '1매당', 432, 60, '매', '170g 60매',
             '상하목장 유기농 어린이 고칼슘치즈 170g 60매. 43% 할인 25,900원, 1매당 432원.'),
 # ---------------- 음료·유제품 10 ----------------
 '4102017': ('매일유업 아몬드브리즈 오리지널 190ml 48팩', '🥛', ['family', 'kids'], '1팩당', 852, 48, '팩', '190ml×48팩',
             '아몬드브리즈 오리지널 190ml 48팩. 34% 할인 40,900원, 1팩당 852원.'),
 '4101884': ('매일유업 매일두유 99.9 서리태 190ml 24팩', '🥛', ['family'], '1팩당', 829, 24, '팩', '190ml×24팩',
             '국산 서리태로 만든 매일두유 99.9 서리태 190ml 24팩. 40% 할인 19,900원, 1팩당 829원.'),
 '3453312': ('오가닉디노 유기농 무첨가 과채주스 100ml×40팩 (감귤/사과/포도/딸기/청포도)', '🧃', ['toddler', 'kids'], '1팩당', 1148, 40, '팩', '100ml×8팩×5세트',
             '유기농 과채주스 5종 100ml 40팩. 39% 할인 45,900원, 1팩당 1,148원.'),
 '3873354': ('서울우유 오렌지나무 150ml×24개', '🧃', ['toddler', 'kids'], '1팩당', 479, 24, '팩', '150ml×24개',
             '서울우유 오렌지나무 150ml 24개. 31% 할인 11,500원, 1팩당 479원.'),
 '2477482': ('매일유업 피크닉 청포도 200ml 24팩', '🧃', ['kids', 'family'], '1팩당', 525, 24, '팩', '200ml×24팩',
             '매일유업 피크닉 청포도 200ml 24팩. 36% 할인 12,600원, 1팩당 525원.'),
 '3987594': ('매일유업 매일야채 고농축 호박의 힘 125ml 24팩', '🧃', ['toddler', 'kids'], '1팩당', 954, 24, '팩', '125ml×24팩',
             '매일야채 고농축 호박의 힘 125ml 24팩. 33% 할인 22,900원, 1팩당 954원.'),
 '3739448': ('팔도 뽀로로 음료 10종 15+15 골라담기', '🧃', ['toddler', 'kids'], '1개당', 960, 30, '개', '10종 골라담기 15+15(총 30개)',
             '뽀로로 음료 10종 골라담기 15+15 총 30개. 27% 할인 28,800원, 1개당 960원. 과일·야채음료 구매 1위.'),
 '4041878': ('파이토메이드 하루의시작 유기농 ABC주스 145ml×24팩', '🧃', ['toddler', 'kids', 'family'], '1팩당', 575, 24, '팩', '145ml×24팩',
             '유기농 사과·비트·당근 ABC주스 145ml 24팩. 48% 할인 13,800원, 1팩당 575원.'),
 '2841746': ('매일유업 매일 바이오 ZERO 190ml 24팩', '🥛', ['family', 'kids'], '1팩당', 721, 24, '팩', '190ml×24팩',
             '매일 바이오 ZERO 190ml 24팩. 27% 할인 17,300원, 1팩당 721원.'),
 '3869109': ('서울우유 리이브 사과 190ml×24개', '🧃', ['toddler', 'kids'], '1팩당', 538, 24, '팩', '190ml×24개',
             '서울우유 리이브 사과 190ml 24개. 31% 할인 12,900원, 1팩당 538원.'),
 # ---------------- 과일·채소 6 ----------------
 '2950065': ('산해직송 [햇수확] 정품 김천 샤인머스켓 2kg (총 4수)', '🍇', ['family', 'kids'], '100g당', 795, 2000, 'g', '2kg(총 4수)',
             '국산 프리미엄 김천 샤인머스켓 2kg. 77% 할인 15,900원, 100g당 795원.'),
 '3967622': ('늘신선 [산지직송] 햇 신고배 4.5kg 중소과', '🍐', ['family', 'kids'], '100g당', 242, 4500, 'g', '4.5kg 중소과',
             '산지직송 햇 신고배 4.5kg. 65% 할인 10,900원, 100g당 242원.'),
 '3933372': ('감동몰 [산지직송] 고흥 골드 키위 2kg', '🥝', ['family', 'kids'], '100g당', 495, 2000, 'g', '2kg',
             '국내산 고흥 골드 키위 2kg. 54% 할인 9,900원, 100g당 495원.'),
 '4018472': ('늘신선 프리미엄 토망고 500g×4팩 (2kg, 청포도/망고향)', '🍅', ['family', 'kids'], '100g당', 575, 2000, 'g', '2kg(500g×4팩)',
             '망고향 토망고 500g 4팩(2kg). 61% 할인 11,490원, 100g당 575원. 쌀·채소 구매 1위.'),
 '3937760': ('늘신선 [익산] 산지직송 햇 양파 5kg', '🧅', ['family'], '100g당', 132, 5000, 'g', '5kg',
             '익산 산지직송 햇 양파 5kg. 67% 할인 6,600원, 100g당 132원.'),
 '4090111': ('늘신선 [부여] 무농약 GAP 유러피안 샐러드 채소 1kg', '🥬', ['family', 'kids'], '100g당', 830, 1000, 'g', '1kg 내외(샐러드 3~6종)',
             '부여 무농약 GAP 유러피안 샐러드 채소 1kg. 60% 할인 8,300원, 100g당 830원.'),
 # ---------------- 분유·이유식 7 ----------------
 '4227547': ('남양유업 초유성분 아이엠마더 800g 1·2·3단계 6개입', '🍼', ['infant', 'toddler'], '1캔당', 34023, 6, '캔', '800g×6캔(1단계/2단계/3단계)',
             '초유성분 아이엠마더 800g 6캔(1·2·3단계 선택). 13% 할인 204,140원, 1캔당 34,023원. 6개월 무이자할부.'),
 '4228283': ('남양유업 첫 100일 분유 (산양/아이엠마더/임페리얼XO 택1) 360g 3개입', '🍼', ['infant'], '1캔당', 9080, 3, '캔', '360g×3개입(산양/아이엠마더/임페리얼XO 택1)',
             '첫 100일 분유 3종 중 택1 360g 3개입. 36% 할인 27,240원, 1캔당 9,080원.'),
 '4227548': ('남양유업 유기농 산양분유 800g 1·2·3단계 3개입', '🍼', ['infant', 'toddler'], '1캔당', 45860, 3, '캔', '800g×3개입(1단계/2단계/3단계)',
             '유기농 산양분유 800g 3캔(1·2·3단계 선택). 20% 할인 137,580원, 1캔당 45,860원. 6개월 무이자할부.'),
 '4278424': ('일동후디스 트루맘 초유밀 플러스 90g 3캔', '🍼', ['infant', 'toddler'], '1캔당', 14333, 3, '캔', '90g×3캔',
             '트루맘 초유밀 플러스 90g 3캔. 37% 할인 43,000원, 1캔당 14,333원.'),
 '3505717': ('짱죽 냉장이유식 초기 미음 (5개월부터) 140g', '🥣', ['infant'], '100g당', 2429, 140, 'g', '140g 1개',
             '5개월부터 먹는 냉장 이유식 초기 미음 140g. 43% 할인 3,400원, 100g당 2,429원.'),
 '3476580': ('짱죽 냉장이유식 후기 진밥 (11개월부터) 160g', '🥣', ['toddler'], '100g당', 3250, 160, 'g', '160g 1개',
             '11개월부터 먹는 냉장 이유식 후기 진밥 160g. 20% 할인 5,200원, 100g당 3,250원.'),
 '3477564': ('짱죽 냉장이유식 어린이 반찬 19종', '🥣', ['toddler', 'kids'], '', None, None, '', '19종 중 택1(1개)',
             '짱죽 냉장 이유식 어린이 반찬 19종 골라담기. 20% 할인 5,200원. 이유식 반찬을 한 가지씩 골라 담기 좋아요.'),
 # ---------------- 냉동·간편식 7 ----------------
 '2581153': ('아임닭 맛있는 두부 볶음밥 200g 4종 12팩', '🍚', ['family', 'kids'], '1팩당', 1575, 12, '팩', '200g×12팩(4종)',
             '맛있는 두부 볶음밥 4종 200g 12팩. 61% 할인 18,900원, 1팩당 1,575원.'),
 '4055976': ('CJ제일제당 비비고 왕교자 1.05kg×2 + 김치 왕교자 1.05kg×2', '🥟', ['family', 'kids'], '1개당', 9475, 4, '개', '1.05kg×4개(왕교자 2+김치 왕교자 2)',
             '비비고 왕교자·김치 왕교자 각 1.05kg 2개씩 총 4개. 26% 할인 37,900원, 1개당 9,475원.'),
 '3947100': ('한우물 참치김치 구운주먹밥 100g×5 + 참치마요 구운주먹밥 100g×5', '🍙', ['kids', 'family'], '1개당', 1210, 10, '개', '100g×10개(참치김치 5+참치마요 5)',
             '참치김치·참치마요 구운주먹밥 각 5개씩 총 10개. 47% 할인 12,100원, 1개당 1,210원.'),
 '4014953': ('CJ제일제당 고메 소바바 순살 210g 3+3 골라담기', '🍗', ['family', 'kids'], '1개당', 4583, 6, '개', '210g×6개(5종 골라담기 3+3)',
             '고메 소바바 순살 5종 골라담기 3+3 총 6개. 32% 할인 27,500원, 1개당 4,583원.'),
 '1674960': ('유혜광돈까스 수제통등심돈까스 10장 (1팩 2개·총 5팩)', '🍤', ['family', 'kids'], '1장당', 1990, 10, '장', '10장(1팩당 2개·총 5팩)·소스 없음',
             '수제 통등심 돈까스 10장(2장×5팩). 24% 할인 19,900원, 1장당 1,990원. 소스는 포함되지 않습니다.'),
 '2247011': ('오뚜기 냉동 피자 14종 골라담기 (이딸리아나/크러스트/콤비네이션/불고기 등)', '🍕', ['family', 'kids'], '', None, None, '', '14종 골라담기',
             '오뚜기 냉동 피자 14종 골라담기. 33% 할인 26,950원. 에어프라이어·후라이팬으로 간편하게 한 끼.'),
 '4230087': ('욜로부로 팔도진미 수원식 뼈없는 순살 왕 갈비탕 500g×4팩', '🍲', ['family', 'kids'], '1팩당', 3975, 4, '팩', '500g×4팩',
             '팔도진미 수원식 뼈없는 순살 왕 갈비탕 500g 4팩. 30% 할인 15,900원, 1팩당 3,975원.'),

}

def round_half_up(x):
    return int(math.floor(x + 0.5))

ship_disp = {}
for g in META:
    s = ships[g]
    ship_raw = s['ship']
    reg = s['region']
    if ship_raw.startswith('무료배송'):
        if '지역별 차등배송비' in ship_raw:
            reg = '지역별 차등배송비' + (('·' + reg) if reg else '')
        if reg:
            ship_disp[g] = '무료배송(' + reg + ')'
        else:
            ship_disp[g] = '무료배송'
    else:
        if '지역별 차등배송비' in ship_raw:
            ship_raw = ship_raw.replace(' · 지역별 차등배송비', '')
            reg = '지역별 차등배송비' + (('·' + reg) if reg else '')
        ship_disp[g] = ship_raw + ((' · ' + reg) if reg else '')

def review_str(g):
    n = details[g]['reviewCount']
    avg = vc.get(g, {}).get('reviewAvg')
    if n == 0 or not avg:
        return '리뷰 0'
    return '리뷰 %s(%s)' % (format(n, ','), format(float(avg), '.1f'))

def rank_str(g):
    return ships[g]['rank']

def avg_str(g):
    n = details[g]['reviewCount']; avg = vc.get(g, {}).get('reviewAvg')
    if n == 0 or not avg: return '리뷰 0'
    return '평점 %s·리뷰 %s' % (format(float(avg), '.1f'), format(n, ','))

items = []
bi = 0
for cat in ['간식', '음료·유제품', '과일·채소', '분유·이유식', '냉동·간편식']:
    for g in final[cat]:
        bi += 1
        d = details[g]; s = ships[g]; m = META[g]
        name, emoji, ages, ul, uv, ub, uw, comp, note = m
        assert d['price'] == vc[g]['price'] and d['was'] == vc[g]['was'], g
        price, was, disc = d['price'], d['was'], d['disc']
        assert was > price and disc == int((was - price) / was * 100)
        # unit price consistency check
        if uv is not None:
            calc = round_half_up(price / ub) if ul in ('1봉당', '1팩당', '1개당', '1캔당', '1장당', '1매당', '1포당') else round_half_up(price / (ub / 100.0)) if ul == '100g당' else None
            assert calc == uv, (g, ul, uv, calc)
        badges = ['무료배송'] if d['isFreeDelivery'] else []
        unit_phrase = ('%s %s원' % (ul, format(uv, ','))) if ul and uv is not None else ''
        if unit_phrase:
            comp_unit = comp + ' · ' + unit_phrase
        else:
            comp_unit = comp
        # condition parts
        parts = ['%s → %s원(%d%%)' % (format(was, ','), format(price, ','), disc), ship_disp[g], comp_unit]
        if s['insta']:
            parts.append(s['insta'])
        if s['disc_pay']:
            parts.append(s['disc_pay'])
        if s['dep']:
            parts.append('지금 주문 시 12/21(월) 출발')
        if s['eta']:
            parts.append(s['eta'])
        parts.append(review_str(g))
        if s['rank']:
            parts.append(s['rank'])
        condition = ' · '.join(parts)
        # sourceNote
        np = []
        np.append('%s 오늘의집 상품 페이지 확인' % NOW)
        np.append('정가 %s원 → %s원(%d%%)' % (format(was, ','), format(price, ','), disc))
        np.append(comp_unit)
        if ship_disp[g].startswith('무료배송') and '(' in ship_disp[g]:
            ship_note = ship_disp[g].replace('무료배송(', '무료배송(일반택배, ', 1)
        elif ship_disp[g] == '무료배송':
            ship_note = '무료배송(일반택배)'
        else:
            ship_note = ship_disp[g] + ' · 일반택배'
        np.append(ship_note)
        if s['dep'] and s['eta']:
            np.append('지금 주문 시 12/21(월) 출발·' + s['eta'])
        elif s['dep']:
            np.append('지금 주문 시 12/21(월) 출발')
        elif s['eta']:
            np.append(s['eta'])
        np.append('재고 있음(isSoldOut false)·구매가능(isBuyable true)')
        np.append(avg_str(g))
        if s['insta']:
            np.append(s['insta'])
        if s['disc_pay']:
            np.append(s['disc_pay'])
        if s['rank']:
            np.append(s['rank'])
        np.append('교체 사유: addedAt 72시간 경과(2026-12-17) 상품 대체 등록')
        sourceNote = ' · '.join(np)
        items.append({
            'id': 'new-20261220-b%d' % bi,
            'name': name,
            'brand': d['brand'],
            'price': price,
            'was': was,
            'disc': disc,
            'unitLabel': ul,
            'unitValue': uv,
            'unitBase': ub,
            'unitWord': uw,
            'badges': badges,
            'condition': condition,
            'source': '오늘의집',
            'sourceNote': sourceNote,
            'checked': NOW,
            'url': 'https://store.ohou.se/goods/' + g,
            'refUrl': '',
            'note': note,
            'ages': ages,
            'cat': cat,
            'emoji': emoji,
            'image': imgs[g]['url'],
            'addedAt': ADDED,
        })

json.dump(items, open(W + '/draft_partB.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', len(items), 'NOW', NOW)
from collections import Counter
print(Counter(x['cat'] for x in items))
print('ids', items[0]['id'], items[-1]['id'])
print(json.dumps(items[0], ensure_ascii=False, indent=1))
