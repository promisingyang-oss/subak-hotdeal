import json, os, re, datetime
P = '/workspace/subak-hotdeal/deals.json'
D = json.load(open(P, encoding='utf-8'))
os.chdir('/workspace/subak-hotdeal/work/20261214-1700')

T = ('2026-12-14 15:04', '2026-12-14 15:05', '2026-12-14 15:06', '2026-12-14 15:07')
targets = [x for x in D['deals'] if x['checked'] in T]
assert len(targets) == 33, len(targets)

def ohou_deliv(fid):
    s = open(f'pages/{fid}.html').read()
    m = re.search(r'>(\d\d/\d\d\(.\))</span> 이내 도착 예정 <b[^>]*>(\d+)', s)
    return f"· {m.group(1)} 이내 도착 {m.group(2)}%" if m else ""

musinsa_browser = {
 'new-20261214-1': '무신사 최종 29,910원(정가 60,000원·50%) 유지·구매 가능·12/17(목) 도착 예정 99%(결제 3일 이내 발송) → 유지',
 'new-20261208-4': '무신사 최종 21,330원(정가 40,000원·47%) 유지·재고 있음·후기 68(4.9)·오늘 22시까지 결제 시 내일(화) 도착보장·타임특가 D-2 → 유지',
 'new-20261201-07': '무신사 최종 12,900원(정가 21,000원·39%) 유지·재고 있음·후기 20(5.0) → 유지',
 'new-20261129-25': '무신사 최종 120,340원(정가 239,000원·50%) 유지·재고 있음·결산 빅세일 → 유지',
}
gm_notes = {
 'new-20261205-04': '탑텐키즈 공용 경량 점퍼 20,720원 쿠폰가(79,900원·74%) 유지·무료배송(한진)·내일 12/15(화) 출발 예정 → 유지',
 'new-20261201-14': '네이쳐러브메레 흡착식판 모음전 21,200원 쿠폰가(26,500원·20%) 유지·오늘출발 마감(내일 출발) → 유지',
 'new-20261129-32': 'HACCP 군만두 1.4kg×2봉 12,760원 쿠폰가(14,500원·12%) 유지·오늘출발 마감(내일 출발) → 유지',
 'new-20261129-12': '산지직송 세척사과 5kg 11,990원 할인가(14,100원·14%) 유지·12/17(목) 출발 예정 → 유지',
}
kakao_notes = {
 'new-20261129-37': '프레벨롱 국산 과일퓨레 세트+1팩 증정 28,500원~(33,000원·13%) 유지·무료배송·후기 4.0(28) → 유지',
}

counts = {'오늘의집': 0, '무신사': 0, '29CM': 0, 'G마켓': 0, '카카오톡딜': 0}
replaced = []
out = []
for x in D['deals']:
    if x['checked'] not in T:
        out.append(x)
        continue
    i = x['id']
    if i == 'new-20261206-01':
        replaced.append(x)
        continue
    if x['source'] == '오늘의집':
        s = open(f'pages/{i}.html').read()
        m = re.search(r'"price":\{"regularPrice":(\d+),"sellingPrice":(\d+)', s)
        so = re.search(r'"isSoldOut":(true|false)', s)
        assert m and m.group(2) == str(x['price']) and m.group(1) == str(x['was']), (i, m.groups() if m else None)
        assert so and so.group(1) == 'false', i
        note = f"· 12/14 17:03 재확인(오늘의집 판매가 {x['price']:,}원(정가 {x['was']:,}원) 유지·판매중{ohou_deliv(i)} → 유지)"
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 17:03'
        counts['오늘의집'] += 1
    elif x['source'] == '29CM':
        s = open(f'pages/{i}.html').read()
        m = re.search(r'"offers":\{"@type":"Offer","price":(\d+),"priceCurrency":"KRW","availability":"https://schema.org/(\w+)"', s)
        assert m and int(m.group(1)) == x['price'] and m.group(2) == 'InStock', (i, m.groups() if m else None)
        note = f"· 12/14 17:03 재확인(29CM 판매가 {x['price']:,}원(정가 {x['was']:,}원) 유지·InStock → 유지)"
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 17:03'
        counts['29CM'] += 1
    elif x['source'] == '무신사':
        if i in musinsa_browser:
            note = '· 12/14 17:05 재확인(' + musinsa_browser[i] + ')'
            x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
            x['checked'] = '2026-12-14 17:05'
        else:
            s = open(f'pages/{i}.html').read()
            gp = re.search(r'"goodsPrice":\{"salePrice":(\d+),"normalPrice":(\d+),"discountRate":(\d+)', s)
            assert gp and gp.group(2) == str(x['was']), (i, gp.groups() if gp else None, x['was'])
            assert f'"finalPrice":{x["price"]}' in s or f'"couponPrice":{x["price"]}' in s, i
            assert '"availability":"https://schema.org/InStock"' in s and '"isSoldOut":true' not in s, i
            disc = round(100 - 100 * x['price'] / x['was'])
            note = f"· 12/14 17:03 재확인(무신사 최종 {x['price']:,}원(정가 {x['was']:,}원·{disc}%) 유지·재고 있음 → 유지)"
            x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
            x['checked'] = '2026-12-14 17:03'
        counts['무신사'] += 1
    elif x['source'] == 'G마켓':
        note = '· 12/14 17:06 재확인(G마켓 ' + gm_notes[i] + ')'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 17:06'
        counts['G마켓'] += 1
    elif x['source'] == '카카오톡딜':
        note = '· 12/14 17:08 재확인(카카오톡딜 ' + kakao_notes[i] + ')'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 17:08'
        counts['카카오톡딜'] += 1
    else:
        raise SystemExit('unexpected source ' + x['source'])
    out.append(x)

assert len(replaced) == 1, replaced
old = replaced[0]
print('교체 대상:', old['id'], old['name'], old['price'], '->', 17900)

new_item = {
 "id": "new-20261214-5",
 "name": "(신선집중) 고당도 달콤한 영천 샤인머스켓 2kg",
 "brand": "농부야부탁해",
 "price": 10950,
 "was": 11900,
 "disc": 7,
 "unitLabel": "100g당",
 "unitValue": 548,
 "unitBase": 2000,
 "unitWord": "g",
 "badges": ["무료배송"],
 "condition": "쿠폰가 7% 할인 · 무료배송(CJ택배) · 2kg · 12/16(수) 출발 · 12/17(목)까지 87%",
 "source": "G마켓",
 "sourceNote": "10,950원 쿠폰가(기존가 11,900원·7%) · 경북 영천 산지직송 2kg · 평점 4.3(상품평 5,507) · 무료배송(CJ택배, 제주 3,000원·도서산간 4,000원) · 12/16(수) 출발 예정 · 12/17(목)까지 87% · 2026-12-14 17:07 G마켓 상품 페이지 확인",
 "checked": "2026-12-14 17:07",
 "url": "https://item.gmarket.co.kr/Item?goodscode=4272640284",
 "refUrl": "",
 "note": "교체사유: 오늘의집 익산 샤인머스켓 2kg이 12,300원 → 17,900원(정가 49,900원)으로 올라, 같은 과일·채소 카테고리의 G마켓 특가로 교체. 영천 산지직송 2kg 10,950원, 100g당 548원, 무료배송.",
 "ages": ["family", "kids"],
 "cat": "과일·채소",
 "emoji": "🍇",
 "image": "https://gdimg.gmarket.co.kr/4272640284/still/600?ver=1796521264",
 "addedAt": "2026-12-14T17:07:00+09:00",
}
out.append(new_item)
D['deals'] = out
assert len(D['deals']) == 100, len(D['deals'])
print('deals updated:', counts)

# ---- lives: 17:00 12/14 시작분 제거 ----
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
removed = []
kept = []
for l in D['lives']:
    if l['date'] == '2026-12-14' and l['time'] <= '17:00':
        removed.append(l)
    else:
        kept.append(l)
print('라이브 제거:', [(l['time'], l['title'][:30]) for l in removed])

new_lives = [
 {"id": "lv-20261215-1000", "date": "2026-12-15", "time": "10:00", "platform": "네이버 쇼핑라이브",
  "title": "하기스⭐홀리데이 스페셜 라이브🚩선착순 트리플 할인 +최대16%적립",
  "tag": "🏆10시 선착순! 7%할인쿠폰",
  "note": "하기스 스토어 · 2027 NEW 네이처메이드 밤부 2박스 5단계(44매X4팩)여아+1박스 3단계(64매X2팩)남아 팬티형 기저귀 316,800원 → 261,000원(17%) · 무료배송",
  "url": "https://shoppinglive.naver.com/livebridge/2089561",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTFfNzAg/MDAxNzk2OTY1OTQ1NDA1.Ps3d1eHCeyHzadXojWbxEmarqJQuKl6sTtTd8OqkRYAg.we29MRUnCInbDlB6aRD6XYKsYcySP_1y0_QeDkP9wvwg.JPEG/image.jpg?type=w600_q90"},
 {"id": "lv-20261215-1100", "date": "2026-12-15", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "[키즈라이브] 26년 결산 최대 혜택 라이브",
  "tag": "신제품출시",
  "note": "에코맘의산골이유식 · [산골] 실온이유식 고루고루 실속세트(8봉) 28,000원 → 19,000원(32%) · 배송비 3,000원",
  "url": "https://shoppinglive.naver.com/livebridge/2086962",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMDhfMjQ3/MDAxNzk2NzA5NzMzODg0.kombwnpCL1EQeHmoPUgncSGQ_igCKwLW5IA8L32B4BEg.TzTzY-xTIxNsAlgCesVpWqQbuamBIeRO-1LLreqEhXUg.JPEG/image.jpg?type=w600_q90"},
 {"id": "lv-20261217-1100", "date": "2026-12-17", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "✨리틀그라운드✨ 스쿨백 SET, 홀리데이 혜택 총집합💗",
  "tag": "🔥 라이브 단독 최대 50%",
  "note": "리틀그라운드 · SET 윙켄 BL듀오포켓스쿨백(SET_S76105491) 266,000원 · 배송비 2,500원",
  "url": "https://shoppinglive.naver.com/livebridge/2123372",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTBfMTM2/MDAxNzk2ODg4Mzg4NTY2.JwKsZR6a4A1jO4B3j4x6KXYjbaJhVxAhPvtGrmgBr9Yg._jBCwJPKIYSSoGe1Bqgo65niWLvpLWvSHnFrCzdgMR0g.PNG/image.png?type=w600_q90"},
 {"id": "lv-20261218-1100", "date": "2026-12-18", "time": "11:00", "platform": "네이버 쇼핑라이브",
  "title": "[블루밍데이즈] ~54% 도스 안아픈 아기 어린이 칫솔",
  "tag": "🎁라이브 중 구매인증 5분 커피쿠폰",
  "note": "DOS in Advance · 도스 유아 어린이칫솔 1단계 어금니칫솔 12개 46,800원 → 28,850원(38%) · 배송비 3,000원",
  "url": "https://shoppinglive.naver.com/livebridge/2095884",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTFfMjE2/MDAxNzk2OTc5MzIxNjMy.5ifJ678M9LtYSgQzg4aHF-IY3Pyl9_HjdoBXfXC_wHog.3vS13SqWw6gSLONYub5BkA3EvjCnvV_39BZjZUr0OK4g.JPEG/image.jpg?type=w600_q90"},
]
ids = {l['id'] for l in kept}
for nl in new_lives:
    assert nl['id'] not in ids, nl['id']
# 같은 날짜 마지막 항목 뒤에 삽입
for nl in new_lives:
    idx = max([k for k, l in enumerate(kept) if l['date'] == nl['date']] or [len(kept) - 1])
    kept.insert(idx + 1, nl)
D['lives'] = kept
print('lives:', len(removed), '제거 →', len(D['lives']), '건')
from collections import Counter
print(Counter(l['date'] for l in D['lives']))

D['updatedAt'] = now.replace(microsecond=0).isoformat()
json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updatedAt', D['updatedAt'])
print('deals', len(D['deals']), 'lives', len(D['lives']), 'weekend', len(D['weekend']), 'gonggu', len(D['gonggu']))
