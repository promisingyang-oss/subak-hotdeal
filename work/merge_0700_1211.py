import json, datetime
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST).replace(second=0, microsecond=0)
stamp = now.isoformat()
human = now.strftime('%Y-%m-%d %H:%M')

p1 = json.load(open('work/draft_part1.json', encoding='utf-8'))
gg = json.load(open('work/draft_gonggu.json', encoding='utf-8'))
cur = json.load(open('deals.json', encoding='utf-8'))

# 초안의 weekendNote는 2026-12-11 07:12 실제 관측 시각 표기 — 미래가 아니므로 그대로 둔다.
wnote = p1['weekendNote']
assert '2026-12-11 07:12 기준' in wnote

# draft_gonggu.json의 gongguUpdatedAt(07:50)은 미래 시각 → 실제 통합 시각으로 정정
gongguUpdatedAt = min(gg['gongguUpdatedAt'], stamp)
if gongguUpdatedAt == stamp:
    note_fix = True
else:
    note_fix = False

out = {
    'updatedAt': stamp,
    'note': cur['note'],
    'deals': p1['deals'],
    'lives': p1['lives'],
    'weekend': p1['weekend'],
    'weekendNote': wnote,
    'weekendUpdatedAt': p1['weekendUpdatedAt'],
    'gonggu': gg['gonggu'],
    'gongguNote': gg['gongguNote'],
    'gongguUpdatedAt': gongguUpdatedAt,
    # 오늘 회차에서 공구 링크·이미지까지 다시 확인했으므로(work/gg1211/verify_table.md, 07:16 산출) 확인 시각을 오늘로 갱신
    'gongguLinkCheckedAt': min('2026-12-11 07:16', human),
}

for k in ('deals', 'lives', 'weekend', 'gonggu'):
    ids = [x['id'] for x in out[k]]
    assert len(ids) == len(set(ids)), (k, 'dup')

# 건수 검증 (브리프: deals 100 · lives 100 · weekend 33 · gonggu 50)
assert len(out['deals']) == 100, len(out['deals'])
assert len(out['lives']) == 100, len(out['lives'])
assert len(out['weekend']) == 33, len(out['weekend'])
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

# 미래 시각 금지
assert out['updatedAt'] <= stamp
assert out['weekendUpdatedAt'] <= stamp, out['weekendUpdatedAt']
assert out['gongguUpdatedAt'] <= stamp, out['gongguUpdatedAt']
assert out['gongguLinkCheckedAt'] <= human, out['gongguLinkCheckedAt']
future_checked = [d['id'] for d in out['deals'] if d.get('checked', '') > human]
assert not future_checked, future_checked
future_live = [l['id'] for l in out['lives'] if l['date'] > '2026-12-17']
assert not future_live, future_live

with open('deals.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    f.write('\n')

print('merged', {k: (len(out[k]) if isinstance(out[k], list) else out[k])
                 for k in ('deals', 'lives', 'weekend', 'gonggu', 'updatedAt',
                           'weekendUpdatedAt', 'gongguUpdatedAt', 'gongguLinkCheckedAt')})
print('gongguUpdatedAt corrected from', gg['gongguUpdatedAt'], '->', out['gongguUpdatedAt'])
print('note preserved:', out['note'][:40])
