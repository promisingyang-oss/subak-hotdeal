import json, datetime, collections, shutil, re, subprocess, sys, os

W = "/workspace/subak-hotdeal/work/20261223-1100"
ROOT = "/workspace/subak-hotdeal"
KST = datetime.timezone(datetime.timedelta(hours=9))

# backups (original preserved)
for src, dst in [("deals.json", W + "/deals.backup.1100_1223.json"),
                 ("index.html", W + "/index.backup.html"),
                 ("SOURCES.md", W + "/SOURCES.backup.md")]:
    if not os.path.exists(dst):
        shutil.copyfile(ROOT + "/" + src, dst)

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
STAMP = NOW.isoformat()
CHECKED = NOW.strftime("%Y-%m-%d %H:%M")
print("NOW", STAMP, "CHECKED", CHECKED)

d = json.load(open(ROOT + "/deals.json", encoding="utf-8"))
backup = json.load(open(W + "/deals.backup.1100_1223.json", encoding="utf-8"))
oA = json.load(open(W + "/old_ids_partA.json", encoding="utf-8"))
oB = json.load(open(W + "/old_ids_partB.json", encoding="utf-8"))
newA = json.load(open(W + "/draft_partA.json", encoding="utf-8"))
newB = json.load(open(W + "/draft_partB.json", encoding="utf-8"))
oldA, oldB = oA["ids"], oB["ids"]
assert len(oldA) == 36 and len(oldB) == 39 and len(newA) == 36 and len(newB) == 39

# in-place replacement: old ids in array order match old_ids list order; new items same category order
arr_ids = [x["id"] for x in d["deals"]]
arr_oldA = [i for i in arr_ids if i in set(oldA)]
arr_oldB = [i for i in arr_ids if i in set(oldB)]
assert arr_oldA == oldA and arr_oldB == oldB, (arr_oldA[:3], oldA[:3])

by_id = {x["id"]: x for x in d["deals"]}

# category-wise mapping (old ids in array order -> new draft items in draft order)
def replace_part(old_ids, new_items):
    old_buckets = collections.defaultdict(list)
    for oid in old_ids:  # old_ids is in deals array order
        old_buckets[by_id[oid]["cat"]].append(oid)
    new_buckets = collections.defaultdict(list)
    for n in new_items:
        new_buckets[n["cat"]].append(n)
    assert {k: len(v) for k, v in old_buckets.items()} == {k: len(v) for k, v in new_buckets.items()}, (dict(old_buckets.keys()), dict(new_buckets.keys()))
    for cat in old_buckets:
        for oid, new in zip(old_buckets[cat], new_buckets[cat]):
            idx = arr_ids.index(oid)
            d["deals"][idx] = new
            print("  replace", oid, "->", new["id"], cat)

replace_part(oldA, newA)
replace_part(oldB, newB)

# lives: remove broadcasts already started (<= NOW)
def live_dt(l):
    return datetime.datetime.strptime(l["date"] + " " + l["time"], "%Y-%m-%d %H:%M").replace(tzinfo=KST)

past = [l for l in d["lives"] if live_dt(l) <= NOW]
print("past lives removed:", len(past))
for l in sorted(past, key=lambda x: (x["date"], x["time"])):
    print("  -", l["id"], l["date"], l["time"], l["platform"], l["title"][:50])
d["lives"] = [l for l in d["lives"] if live_dt(l) > NOW]
print("lives ->", len(d["lives"]))

d["updatedAt"] = STAMP

# validations
assert len(d["deals"]) == 100, len(d["deals"])
deals = d["deals"]
assert len({x["id"] for x in deals}) == 100
assert len({x["url"] for x in deals}) == 100
assert len({x["name"] for x in deals}) == 100
assert all(x.get("image") for x in deals)
assert not [x for x in deals if x["was"] and x["price"] >= x["was"]]
for x in deals:
    if x["was"] and x.get("disc") is not None:
        assert abs(round((1 - x["price"] / x["was"]) * 100) - x["disc"]) <= 1, x["id"]
for x in deals:
    assert datetime.datetime.fromisoformat(x["addedAt"]) > NOW - datetime.timedelta(hours=72), x["id"]
# old ids gone, new ids present
ids = {x["id"] for x in deals}
assert not (ids & (set(oldA) | set(oldB)))
assert set(x["id"] for x in newA + newB) <= ids
# preserved fields strictly identical
for k in ["note", "weekend", "weekendNote", "weekendUpdatedAt", "gonggu", "gongguNote", "gongguUpdatedAt", "gongguLinkCheckedAt"]:
    assert d[k] == backup[k], k
# kept deals untouched
kept_ids = [x["id"] for x in backup["deals"] if x["id"] not in set(oldA) | set(oldB)]
for kid in kept_ids:
    assert next(x for x in deals if x["id"] == kid) == next(x for x in backup["deals"] if x["id"] == kid), kid
# live checks
assert len(d["lives"]) == len(backup["lives"]) - len(past)
assert len({x["id"] for x in d["lives"]}) == len(d["lives"])
assert len({x["url"] for x in d["lives"]}) == len(d["lives"])
assert all(live_dt(l) > NOW for l in d["lives"])
assert len({x["id"] for x in d["lives"]}) == len(d["lives"])
assert not [l for l in d["lives"] if not l.get("image")]

json.dump(d, open(ROOT + "/deals.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("applied deals", len(deals), "lives", len(d["lives"]), "updatedAt", d["updatedAt"])
print("cats:", collections.Counter(x["cat"] for x in deals))
print("sources:", collections.Counter(x["source"] for x in deals))
print("live dates:", collections.Counter(x["date"] for x in d["lives"]))
print("live platforms:", collections.Counter(x["platform"] for x in d["lives"]))
print("next live:", sorted(d["lives"], key=lambda x: (x["date"], x["time"]))[:3])
