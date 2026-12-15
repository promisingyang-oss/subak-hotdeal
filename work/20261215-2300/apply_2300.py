import json, shutil, sys, datetime

P = 'deals.json'
STAMP = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now().strftime('%Y-%m-%d %H:%M')

d = json.load(open(P, encoding='utf-8'))
shutil.copy(P, 'work/20261215-2300/deals.before.json')

targets = [x for x in d['deals'] if x['source'] != '쿠팡' and x.get('checked') == '2026-12-15 21:12']
print('targets', len(targets))
for x in targets:
    x['checked'] = STAMP

d['updatedAt'] = STAMP.replace(' ', 'T') + ':00+09:00'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('updatedAt', d['updatedAt'])

# integrity
import collections
c = collections.Counter(x.get('checked') for x in d['deals'])
for k, v in sorted(c.items(), key=lambda kv: str(kv[0])):
    print(k, v)
ids = [x['id'] for x in d['deals']]
print('dup ids', len(ids) - len(set(ids)))
print('deals', len(d['deals']), 'lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
