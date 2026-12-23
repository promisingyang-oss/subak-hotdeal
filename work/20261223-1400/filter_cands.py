# -*- coding: utf-8 -*-
import json, re, sys

W = '/workspace/subak-hotdeal/work/20261223-1400'
cards = json.load(open(W + '/probe/cards.json', encoding='utf-8'))
deals = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))['deals']

have_gid = set()
have_name = set()
for x in deals:
    m = re.search(r'/goods/(\d+)', x['url'])
    if m: have_gid.add(m.group(1))
    have_name.add(re.sub(r'\s+', '', x['name']).lower())

RULES = {
    '키즈': (
        ['아동', '키즈', '유아', '실내복', '잠옷', '파자마', '상하복', '패딩', '점퍼', '내복', '부츠', '방한화', '실내화', '슬리퍼', '장화', '우비', '우산', '목도리', '장갑', '방한모', '귀달이', '니트', '맨투맨', '후드집업', '조끼', '패딩조끼', '기모팬츠', '레깅스', '양말', '가방', '운동화', '스니커즈', '베스트', '수면조끼', '털부츠', '삭스', '모자', '볼캡', '비니', '코트', '자켓', '재킷', '셔츠', '티셔츠', '바지', '원피스', '점프수트', '세트'],
        ['어른', '성인', '남성', '여성', '주방', '수납', '장난감', '식기', '그릇', '컵', '기저귀', '물티슈', '분유', '이유식', '침대', '매트', '의자', '책상', '커튼', '이불', '베개', '조명', '스탠드', '액자', '화분', '장식', '트리', '오너먼트', '선물세트', '랜덤박스'],
    ),
    '유아용품': (
        ['아기', '유아', '키즈', '베베', '신생아', '이유식', '젖병', '빨대컵', '식판', '턱받이', '칫솔', '목욕', '침낭', '수유', '체온계', '매트', '안전문', '변기', '손톱', '로션', '세제', '장난감', '완구', '모빌', '기저귀정리', '기저귀함', '워머', '손수건', '흡착', '컵', '수저', '스푼', '포크', '유모차', '아기띠', '카시트', '하이체어', '식탁의자', '범퍼', '가드', '콘센트', '가습기', '아기침대', '유아침대', '아기목욕', '아기식판', '이유식용기', '이유식 큐브', '젖꼭지', '노리개', '아기손톱', '아기빗', '아기체온계', '아기세탁', '아기 섬유유연제', '아기 샴푸', '아기 바디', '아기 크림', '유아 선크림'],
        ['어른', '성인', '커피', '차 ', '식품', '과자', '음료', '주방용', '수납장', '화장대', '소파', 'TV', 'tv'],
    ),
    '과일·채소': (
        ['사과', '감귤', '배', '샤인머스켓', '포도', '딸기', '토마토', '방울토마토', '키위', '바나나', '오렌지', '만감', '채소', '양파', '상추', '샐러드', '쌈채소', '대추', '블루베리', '망고', '고구마', '감자', '과일', '호박', '버섯', '브로콜리', '파프리카', '오이', '당근', '깐마늘'],
        ['어른', '성인', '선물세트', '스프레이', '즙', '주스', '음료', '과자', '칩', '젤리', '건조', '분말', '가루', '씨앗', '모종'],
    ),
    '간식': (
        ['아기', '유아', '어린이', '키즈', '떡뻥', '과자', '쿠키', '간식', '치즈', '젤리', '요거트', '쌀과자', '한과', '약과', '견과', '건과', '과일칩', '시리얼', '푸딩', '떡', '햇반', '버블', '비스킷', '빵', '쿠키', '두부과자'],
        ['어른', '성인', '남성', '여성', '주방', '수납', '장난감', '식기', '그릇', '사료', '커피', '와인', '맥주', '소주', '담배', '영양제', '건기식', '비타민', '오메가', '유산균', '홍삼', '콜라겐', '바디', '화장'],
    ),
}

def disc_of(t):
    m = re.search(r'\| (\d+) \| %', t)
    return int(m.group(1)) if m else 0

def price_of(t):
    ms = re.findall(r'([\d,]+)원', t)
    return int(ms[0].replace(',', '')) if ms else 0

def name_of(t):
    p = t.split('|')
    return p[1].strip() if len(p) > 1 else t

def brand_of(t):
    return t.split('|')[0].strip()

catf = sys.argv[1] if len(sys.argv) > 1 else None
for cat, (incs, excs) in RULES.items():
    if catf and cat != catf: continue
    cands = []
    for gid, v in cards.items():
        if gid in have_gid: continue
        if cat not in v.get('cats', []): continue
        t = v['txt']; d = disc_of(t); p = price_of(t)
        nm = name_of(t)
        if p < 1000: continue
        if re.sub(r'\s+', '', nm).lower() in have_name: continue
        if not any(k in nm for k in incs) and not any(k in brand_of(t) for k in incs): continue
        if any(k in nm for k in excs): continue
        cands.append((d, p, gid, nm, t))
    cands.sort(key=lambda x: (-x[0], x[1]))
    with open(W + '/probe/cands_%s.tsv' % cat.replace('·', '_'), 'w', encoding='utf-8') as f:
        for d, p, gid, nm, t in cands:
            f.write('%s\t%d\t%d\t%s\n' % (gid, d, p, t))
    print('==', cat, len(cands))
    for d, p, gid, nm, t in cands[:30]:
        print('  ', gid, d, p, nm[:70], '|', t.split('|')[-1].strip()[:20])
