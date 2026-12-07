import json, datetime
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST).replace(second=0, microsecond=0)
stamp = now.isoformat()
human = now.strftime('%Y-%m-%d %H:%M')

p1 = json.load(open('draft_part1.json', encoding='utf-8'))
gg = json.load(open('draft_gonggu.json', encoding='utf-8'))
cur = json.load(open('deals.json', encoding='utf-8'))

# 미래 시각 금지: 초안의 07:20 표기를 실제 통합 시각으로 교체
wnote = p1['weekendNote'].replace('2026-12-08 07:20 기준', '%s 기준' % human)
assert '07:20' not in wnote, wnote[:40]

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
    'gongguUpdatedAt': gg['gongguUpdatedAt'],
    'gongguLinkCheckedAt': gg['gongguLinkCheckedAt'],
}
for k in ('deals','lives','weekend','gonggu'):
    ids=[x['id'] for x in out[k]]
    assert len(ids)==len(set(ids)), (k,'dup')
assert out['gongguUpdatedAt'] <= stamp and out['gongguLinkCheckedAt'] <= stamp
with open('deals.json','w',encoding='utf-8') as f:
    json.dump(out,f,ensure_ascii=False,separators=(',',':'))
    f.write('\n')
print('merged', {k:(len(out[k]) if isinstance(out[k],list) else out[k]) for k in ('deals','lives','weekend','gonggu','updatedAt','weekendUpdatedAt','gongguUpdatedAt','gongguLinkCheckedAt')})
