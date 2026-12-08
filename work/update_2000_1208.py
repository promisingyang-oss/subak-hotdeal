import json
p='deals.json'
d=json.load(open(p))
web=["new-20261208-4","new-20261208-6","new-20261206-01","new-20261205-04","cm29-10",
     "new-20261203-01","new-20261207-1","new-20261130-11","new-20261130-12","new-20261208-5",
     "new-20261204-02","new-20261129-30","new-20261129-29","new-20261201-10","new-20261129-20",
     "new-20261129-19","new-20261129-18","new-20261129-06","new-20261129-05","new-20261129-02",
     "ohou-new-13","ohou-new-12","ohou-new-10","ohou-new-09","ohou-new-07","ohou-new-06","ohou-new-05"]
br=["new-20261130-10","new-20261130-13","new-20261130-09","new-20261203-07"]
ids={x['id']:x for x in d['deals']}
n=0
for i in web:
    assert i in ids, i
    ids[i]['checked']="2026-12-08 20:06"; n+=1
for i in br:
    assert i in ids, i
    ids[i]['checked']="2026-12-08 20:08"; n+=1
d['updatedAt']="2026-12-08T20:09:00+09:00"
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
print('updated',n,'deals',len(d['deals']),'lives',len(d['lives']))
from collections import Counter
print(sorted(Counter(x['checked'] for x in d['deals']).items()))
