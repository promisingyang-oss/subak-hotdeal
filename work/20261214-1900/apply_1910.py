import json, os, re, datetime
P = '/workspace/subak-hotdeal/deals.json'
D = json.load(open(P, encoding='utf-8'))
os.chdir('/workspace/subak-hotdeal/work/20261214-1900')

T = ('2026-12-14 17:03', '2026-12-14 17:05', '2026-12-14 17:06', '2026-12-14 17:07', '2026-12-14 17:08')
targets = [x for x in D['deals'] if x['checked'] in T]
assert len(targets) == 33, len(targets)

musinsa_keep = {
 'new-20261208-4': '무신사 최종 21,330원(정가 40,000원·47%) 유지·구매 가능(오늘 22시까지 결제 시 내일 도착보장)·타임특가 D-2 → 유지',
 'new-20261203-07': '무신사 최종 63,000원(정가 115,000원·45%) 유지·구매 가능(내일 발송 예정) → 유지',
 'new-20261201-07': '무신사 최종 12,900원(정가 21,000원·39%) 유지·재고 있음 → 유지',
 'new-20261201-08': '무신사 최종 12,900원(정가 21,000원·39%) 유지·재고 있음 → 유지',
}
gm_keep = {
 'new-20261205-04': '탑텐키즈 공용 경량 점퍼 20,720원 쿠폰가(79,900원·74%) 유지·무료배송(한진)·내일 12/15(화) 출발 예정·12/16(수) 93% → 유지',
 'new-20261201-14': '네이쳐러브메레 흡착식판 모음전 21,200원 쿠폰가(26,500원·20%) 유지·무료배송(한진)·오늘출발 마감(내일 출발)·12/17(목) 98% → 유지',
 'new-20261129-32': 'HACCP 군만두 1.4kg×2봉 12,760원 쿠폰가(14,500원·12%) 유지·무료배송(CJ)·오늘출발 마감(내일 출발)·12/16(수) 96% → 유지',
 'new-20261129-12': '산지직송 세척사과 5kg 11,990원 할인가(14,100원·14%) 유지·무료배송(CJ)·12/17(목) 출발 예정·12/19(토) 97% → 유지',
 'new-20261214-5': '영천 샤인머스켓 2kg 10,950원 쿠폰가(11,900원·7%) 유지·무료배송(CJ)·12/16(수) 출발 예정·12/17(목) 87% → 유지',
}

counts = {'오늘의집': 0, '무신사': 0, 'G마켓': 0, '29CM': 0, '카카오톡딜': 0}
out = []
for x in D['deals']:
    if x['checked'] not in T:
        out.append(x)
        continue
    i = x['id']
    if x['source'] == '오늘의집':
        s = open(f'pages/{i}.html').read()
        m = re.search(r'"price":\{"regularPrice":(\d+),"sellingPrice":(\d+)', s)
        so = re.search(r'"isSoldOut":(true|false)', s)
        gs = re.search(r'"goodsStatus":"(\w+)"', s)
        assert m and int(m.group(2)) == x['price'] and int(m.group(1)) == x['was'], (i, m.groups() if m else None)
        assert so and so.group(1) == 'false' and gs and gs.group(1) == 'ON_SALE', i
        d = re.search(r'>(\d\d/\d\d\(.\))</span> 이내 도착 예정 <b[^>]*>(\d+)', s)
        dv = f"· {d.group(1)} 이내 도착 {d.group(2)}%" if d else ""
        note = f"· 12/14 19:05 재확인(오늘의집 판매가 {x['price']:,}원(정가 {x['was']:,}원) 유지·판매중{dv} → 유지)"
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 19:05'
        counts['오늘의집'] += 1
    elif x['source'] == '무신사':
        if i == 'new-20261214-1':
            # 가격 인상(29,910 → 32,920원, 45%) → 같은 카테고리 G마켓 잠옷 특가로 교체
            new = {
                "id": "new-20261214-6",
                "name": "캐릭토피아 아동 잠옷 파자마 상하세트 원피스 실내복 남아 여아",
                "brand": "캐릭토피아",
                "price": 11820,
                "was": 46300,
                "disc": 74,
                "unitLabel": "",
                "unitValue": None,
                "unitBase": None,
                "unitWord": "",
                "badges": ["무료배송"],
                "condition": "74% 할인 · 무료배송(한진) · 잠옷/실내복 모음 · 오늘출발 마감(내일 출발) · 12/16(수)까지 89%",
                "source": "G마켓",
                "sourceNote": "74% 할인(정가 46,300원 → 쿠폰가 11,820원) · 무료배송(한진택배)·제주 3,000원 · 3개 이상 구매 시 개당 100원 할인 · 오늘출발 마감(내일 출발) · 12/16(수)까지 도착 89% · 2026-12-14 19:07 G마켓 상품 페이지 확인",
                "checked": "2026-12-14 19:07",
                "url": "https://item.gmarket.co.kr/Item?goodscode=221707680",
                "refUrl": "",
                "note": "교체사유: 오르시떼 아동 C810 파자마 세트(무신사)가 50% 특가 종료로 페이지 판매가 29,910원 → 32,920원(45%)으로 올라, 같은 키즈 잠옷·실내복 카테고리의 G마켓 특가로 교체.",
                "ages": ["toddler", "kids"],
                "cat": "키즈",
                "emoji": "🧦",
                "image": "https://gdimg.gmarket.co.kr/221707680/still/600",
                "addedAt": "2026-12-14T19:07:00+09:00",
            }
            print('REPLACE', i, '->', new['id'], new['name'][:30])
            out.append(new)
            continue
        if i in musinsa_keep:
            note = '· 12/14 19:07 재확인(브라우저 직접 확인 · ' + musinsa_keep[i] + ')'
            x['checked'] = '2026-12-14 19:07'
        else:
            s = open(f'pages/{i}.html').read()
            assert f'"finalPrice":{x["price"]}' in s, i
            assert '"availability":"https://schema.org/InStock"' in s and '"isSoldOut":true' not in s, i
            disc = round(100 - 100 * x['price'] / x['was'])
            note = f"· 12/14 19:07 재확인(무신사 최종 {x['price']:,}원(정가 {x['was']:,}원·{disc}%) 유지·재고 있음 → 유지)"
            x['checked'] = '2026-12-14 19:07'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        counts['무신사'] += 1
    elif x['source'] == 'G마켓':
        note = '· 12/14 19:06 재확인(G마켓 ' + gm_keep[i] + ')'
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 19:06'
        counts['G마켓'] += 1
    elif x['source'] == '29CM':
        s = open(f'pages/{i}.html').read()
        assert f'"price":{x["price"]}' in s or f'"price":"{x["price"]}"' in s, i
        assert 'https://schema.org/InStock' in s, i
        note = f"· 12/14 19:06 재확인(29CM {x['price']:,}원(정가 {x['was']:,}원) 유지·판매중(InStock) → 유지)"
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 19:06'
        counts['29CM'] += 1
    elif x['source'] == '카카오톡딜':
        note = "· 12/14 19:06 재확인(카카오톡딜 28,500원~(33,000원·13%) 유지·무료배송·후기 4.0(28) → 유지)"
        x['sourceNote'] = x['sourceNote'].rstrip() + ' ' + note
        x['checked'] = '2026-12-14 19:06'
        counts['카카오톡딜'] += 1
    else:
        raise SystemExit('unexpected source ' + x['source'])
    out.append(x)

D['deals'] = out
assert len(D['deals']) == 100, len(D['deals'])
print('deals updated:', counts)

# ---- lives: 19:00까지 시작한 12/14 방송 제거 ----
removed, kept = [], []
for l in D['lives']:
    if l['date'] == '2026-12-14' and l['time'] <= '19:00':
        removed.append(l)
    else:
        kept.append(l)
print('라이브 제거:', [(l['time'], l['title'][:40]) for l in removed])
D['lives'] = kept
print('lives:', len(D['lives']))

D['updatedAt'] = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()
print('updatedAt', D['updatedAt'])
json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
