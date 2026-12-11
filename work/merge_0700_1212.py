import json, datetime, collections
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST).replace(second=0, microsecond=0)
stamp = now.isoformat()
human = now.strftime('%Y-%m-%d %H:%M')

p1 = json.load(open('work/draft_part1.json', encoding='utf-8'))
gg = json.load(open('work/draft_gonggu.json', encoding='utf-8'))
cur = json.load(open('deals.json', encoding='utf-8'))

# 초안 시각 점검: 모두 과거(실제 관측 시각)인지 확인
for k in ('weekendUpdatedAt',):
    assert p1[k] <= stamp, (k, p1[k], stamp)
for k in ('gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert gg[k] <= stamp, (k, gg[k], stamp)

out = {
    'updatedAt': stamp,                       # 실제 통합 시점
    'note': cur['note'],                      # 기존 최상위 안내 문구 유지
    'deals': p1['deals'],
    'lives': p1['lives'],
    'weekend': p1['weekend'],
    'weekendNote': p1['weekendNote'],
    'weekendUpdatedAt': p1['weekendUpdatedAt'],   # 실제 예보 조회 시각 07:11
    'gonggu': gg['gonggu'],
    'gongguNote': gg['gongguNote'],
    'gongguUpdatedAt': gg['gongguUpdatedAt'],      # 실제 수집 시각 07:09
    'gongguLinkCheckedAt': gg['gongguLinkCheckedAt'],  # 실제 링크 확인 시각 07:09
}

for k in ('deals', 'lives', 'weekend', 'gonggu'):
    ids = [x['id'] for x in out[k]]
    assert len(ids) == len(set(ids)), (k, 'dup')

# 건수 검증 (브리프: deals 100 · lives 112 · weekend 34 · gonggu 50)
assert len(out['deals']) == 100, len(out['deals'])
assert len(out['lives']) == 112, len(out['lives'])
assert len(out['weekend']) == 34, len(out['weekend'])
assert len(out['gonggu']) == 50, len(out['gonggu'])

# 정합성 검증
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
    if op and pr and isinstance(dc, int):
        calc = round((op - pr) / op * 100)
        assert abs(calc - dc) <= 1, (d['id'], op, pr, dc, calc)
    assert d.get('url', '').startswith('http'), d['id']
for w in out['weekend']:
    assert w.get('url', '').startswith('http'), w['id']

# 미래 시각 금지
assert out['updatedAt'] <= stamp
assert out['weekendUpdatedAt'] <= stamp, out['weekendUpdatedAt']
assert out['gongguUpdatedAt'] <= stamp, out['gongguUpdatedAt']
assert out['gongguLinkCheckedAt'] <= stamp, out['gongguLinkCheckedAt']
future_checked = [d['id'] for d in out['deals'] if d.get('checked', '') > human]
assert not future_checked, future_checked
future_live = [l['id'] for l in out['lives'] if l['date'] > '2026-12-18']
assert not future_live, future_live

with open('deals.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    f.write('\n')

print('merged', {k: (len(out[k]) if isinstance(out[k], list) else out[k])
                 for k in ('deals', 'lives', 'weekend', 'gonggu', 'updatedAt',
                           'weekendUpdatedAt', 'gongguUpdatedAt', 'gongguLinkCheckedAt')})
print('checked dist', sorted(collections.Counter(d['checked'] for d in out['deals']).items(), reverse=True))
print('note preserved:', out['note'][:40])
