import json, collections

NOW = "2026-12-16 08:08"
UPD = "2026-12-16T08:08:00+09:00"

ids = """new-20261210-1 new-20261207-03 new-20261215-1 new-20261205-01 new-20261214-2 new-20261205-03
new-20261204-02 new-20261203-05 new-20261201-20 new-20261201-19 new-20261201-14 new-20261201-10
new-20261201-09 new-20261130-12 new-20261129-32 new-20261129-20 new-20261129-12 new-20261129-06
new-20261129-05 new-20261129-02 ohou-new-13 ohou-new-12 ohou-new-07 ohou-new-04 ohou-new-03
new-20261214-3 ohou-new-01 gmarket-new-01 new-20261214-4 meokkaebi-02 meokkaebi-01 new-20261214-5
new-20261216-1 new-20261216-2""".split()

d = json.load(open('deals.json'))
by = {x['id']: x for x in d['deals']}
missing = [i for i in ids if i not in by]
assert not missing, missing

for i in ids:
    by[i]['checked'] = NOW

d['updatedAt'] = UPD

json.dump(d, open('deals.json','w'), ensure_ascii=False, indent=1)

print('updated', len(ids))
c = collections.Counter(x.get('checked','')[:13] for x in d['deals'])
for k in sorted(c): print(k, c[k])
print('deals', len(d['deals']), 'lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('updatedAt', d['updatedAt'])
