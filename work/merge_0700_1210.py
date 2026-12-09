import json, datetime
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST).replace(second=0, microsecond=0)
stamp = now.isoformat()
human = now.strftime('%Y-%m-%d %H:%M')

p1 = json.load(open('work/draft_part1.json', encoding='utf-8'))
gg = json.load(open('work/draft_gonggu.json', encoding='utf-8'))
cur = json.load(open('deals.json', encoding='utf-8'))

# 초안에 적힌 07:10 기준 표기를 실제 통합 시각으로 교체 (미래 시각 금지)
wnote = p1['weekendNote'].replace('2026-12-10 07:10 기준', '%s 기준' % human)
assert '07:10 기준' not in wnote, wnote[:40]

gongguUpdatedAt = min(gg['gongguUpdatedAt'], stamp)

out = {
    'updatedAt': stamp,
    'note': cur['note'],
    'deals': p1['deals'],
    'lives': p1['lives'],
    'weekend': p1['weekend'],
    'weekendNote': wnote,
    'weekendUpdatedAt': stamp,
    'gonggu': gg['gonggu'],
    'gongguNote': gg['gongguNote'],
    'gongguUpdatedAt': gongguUpdatedAt,
    'gongguLinkCheckedAt': gg['gongguLinkCheckedAt'],
}
for k in ('deals', 'lives', 'weekend', 'gonggu'):
    ids = [x['id'] for x in out[k]]
    assert len(ids) == len(set(ids)), (k, 'dup')

# 정합성 검증
assert len(out['deals']) >= 100 and len(out['gonggu']) == 50
bad = []
for d in out['deals']:
    was, price, disc = d.get('was'), d.get('price'), d.get('disc')
    assert isinstance(price, int) and price > 0, d['id']
    if was is None:
        assert disc is None, d['id']
    else:
        calc = round((was - price) / was * 100)
        if price >= was or abs(calc - disc) > 1:
            bad.append((d['id'], was, price, disc, calc))
assert not bad, bad
for d in out['gonggu']:
    op, pr, dc = d.get('originalPrice'), d.get('price'), d.get('discount')
    if op and pr:
        calc = round((op - pr) / op * 100)
        assert abs(calc - dc) <= 1, (d['id'], op, pr, dc, calc)
assert out['gongguUpdatedAt'] <= stamp and out['gongguLinkCheckedAt'] <= human

with open('deals.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    f.write('\n')
print('merged', {k: (len(out[k]) if isinstance(out[k], list) else out[k]) for k in ('deals', 'lives', 'weekend', 'gonggu', 'updatedAt', 'weekendUpdatedAt', 'gongguUpdatedAt', 'gongguLinkCheckedAt')})
