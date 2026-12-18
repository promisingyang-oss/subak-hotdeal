import json, datetime

W = '/workspace/subak-hotdeal/work/20261218-2005'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2005_1218.json', encoding='utf-8'))
OLD = '2026-12-18 16:10'
STAMP = '2026-12-18 20:10'
NOWISO = '2026-12-18T20:10:00+09:00'
KST = datetime.timezone(datetime.timedelta(hours=9))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

# ---- 1) deals: 오늘의집 17건 재확인 유지 ----
n_ohou = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    assert v['status'] == '200' or v['status'] == 200, (x['id'], v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    assert reg == x['was'], (x['id'], reg, x['was'])
    disc = x['disc']
    assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc)
    note_txt = (' · 12/18 20:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                % (format(live, ','), format(reg, ','), disc, v['rev']))
    x['sourceNote'] += note_txt
    x['checked'] = STAMP
    n_ohou += 1
print('ohou updated', n_ohou)
assert n_ohou == 17, n_ohou

# ---- 2) deals: G마켓 7건 재확인 유지 (web_fetch 확인) ----
gm_notes = {
 'new-20261218-2': (' · 12/18 20:10 재확인(G마켓 24,570원 쿠폰가·기존가 40,900원(39%) 유지·파파스토이몰'
                    '·옵션 01 엘리펀트 유아욕조 24,570원·무료배송 롯데택배·제주 3,000/도서 5,000원'
                    '·오늘출발 마감으로 내일출발 예정·KC 어린이제품 안전인증·상품평 1·구매 5·품절 표기 없음 → 유지)'),
 'new-20261218-3': (' · 12/18 20:10 재확인(G마켓 14,750원 쿠폰가·기존가 16,390원(10%) 유지·방그레 공식'
                    '·무료배송 롯데택배·제주/도서 5,000원·오늘출발 12/21(월) 출발 예정·12/22(화)까지 도착 90%'
                    '·꼭멤버 최대 5% 추가 적립·품절 표기 없음 → 유지)'),
 'new-20261217-a19': (' · 12/18 20:10 재확인(G마켓 6,720원 쿠폰가·기존가 25,700원(73%) 유지·캐릭토피아(15%쿠폰)'
                      '·무료배송 한진택배·제주 3,000/도서 5,000원·오늘출발 12/21(월) 출발 예정·12/22(화)까지 도착 90%'
                      '·3개 이상 사면 개당 100원 할인·품절 표기 없음 → 유지)'),
 'new-20261217-a21': (' · 12/18 20:10 재확인(G마켓 9,900원 할인가·기존가 13,000원(23%) 유지·봉봉e몰'
                      '·1+1 행사(1개 사면 1개 더)·2개 이상 사면 개당 500원 할인·배송비 2,700원 롯데택배'
                      '·제주 5,000/도서산간 8,000원·12/21(월) 출발 예정·품절 표기 없음 → 유지)'),
 'new-20261217-a22': (' · 12/18 20:10 재확인(G마켓 19,410원 쿠폰가·기존가 29,850원(34%) 유지·공식 바이시유 스타배송'
                      '·170~210mm(10단위)·블랙/브라운·상품평 3·구매 3·품절 표기 없음 → 유지)'),
 'new-20261217-a23': (' · 12/18 20:10 재확인(G마켓 40,500원 쿠폰가·기존가 56,900원(28%) 유지·나이키 GTG mall'
                      '·배송비 3,000원 롯데택배·제주 3,000/도서 6,000원·12/26(토)까지 도착 99%'
                      '·어린이제품 안전인증·품절 표기 없음 → 유지)'),
 'new-20261217-a44': (' · 12/18 20:10 재확인(G마켓 34,850원 쿠폰가·기존가 41,000원(15%) 유지·티파타파'
                      '·무료배송 CJ택배·오늘출발 12/21(월) 출발 예정·12/22(화)까지 도착 96%'
                      '·옵션 01 4팩 34,850원·품절 표기 없음 → 유지)'),
}
n_gm = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != 'G마켓':
        continue
    assert x['id'] in gm_notes, x['id']
    x['sourceNote'] += gm_notes[x['id']]
    x['checked'] = STAMP
    n_gm += 1
print('gm updated', n_gm)
assert n_gm == 7, n_gm

# ---- 3) 72시간 경과 확인 (현재 20:10 기준 addedAt <= 2026-12-15 20:10) ----
old = [x['id'] for x in d['deals'] if x.get('addedAt', '') <= '2026-12-15T20:10:00+09:00']
print('addedAt 72h+ :', old)
assert old == [], old
assert len(d['deals']) == 100

d['updatedAt'] = NOWISO

# ---- 4) lives: 20:10 기준 시작 지난 방송 없음(남은 12/18 방송은 20:30 2건) · 신규 없음 ----
cut = datetime.datetime(2026, 12, 18, 20, 4, tzinfo=KST)
removed_lives = [l for l in d['lives'] if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00') <= cut]
print('lives removed', [(l['id'], l['date'], l['time']) for l in removed_lives])
assert removed_lives == [], removed_lives
assert len(d['lives']) == 169, len(d['lives'])
for l in d['lives']:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    assert dt > cut, (l['id'], l['date'], l['time'])
    assert '2026-12-18' <= l['date'] <= '2026-12-25', l['date']

# ---- 5) 보존 필드 확인 ----
for k in ['weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt', 'note']:
    assert d.get(k) == backup.get(k), k
print('preserved fields ok')

json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written. deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
from collections import Counter
print('cats', Counter(x['cat'] for x in d['deals']))
print('sources', Counter(x['source'] for x in d['deals']))
print('checked', Counter(x['checked'] for x in d['deals']))
print('lives by date', Counter(l['date'] for l in d['lives']))
ids=[x['id'] for x in d['deals']]; urls=[x['url'] for x in d['deals']]
print('dup deal ids', len(ids)-len(set(ids)), 'dup deal urls', len(urls)-len(set(urls)))
lids=[l['id'] for l in d['lives']]; lurls=[l['url'] for l in d['lives']]
print('dup live ids', len(lids)-len(set(lids)), 'dup live urls', len(lurls)-len(set(lurls)), 'no image', sum(1 for l in d['lives'] if not l.get('image')))
print('price>=was', sum(1 for x in d['deals'] if x.get('was') and x['price']>=x['was']))
