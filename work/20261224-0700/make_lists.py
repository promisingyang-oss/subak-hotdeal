# -*- coding: utf-8 -*-
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def load(name):
    rows = []
    for line in open(os.path.join(HERE, name), encoding="utf-8"):
        if not line.strip():
            continue
        parts = line.rstrip("\n").split("\t")
        code, label, period, cat, poster, title, host, nums, disc = parts
        rows.append({
            "code": code, "label": label, "period": period, "cat": cat,
            "poster": poster, "title": title, "host": host,
            "nums": [int(x) for x in nums.split(",") if x],
            "disc": int(disc.rstrip("%")) if disc else None,
        })
    return rows

G = load("general_raw.tsv")
F = load("food_raw.tsv")
assert len(G) == 39, len(G)
assert len({r["code"] for r in G}) == 39
gset = {r["code"] for r in G}
Fp = [r for r in F if r["code"] not in gset][:11]
assert len(Fp) == 11, len(Fp)
sel = G + Fp
assert len(sel) == 50 and len({r["code"] for r in sel}) == 50

json.dump({"general": G, "food": F, "foodPick": Fp},
          open(os.path.join(HERE, "lists.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
posters = {}
for r in sel:
    code, path = r["poster"].split("/", 1)
    assert code == r["code"], (code, r["code"])
    posters[r["code"]] = path
json.dump(posters, open(os.path.join(HERE, "posters.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("general", len(G), "food total", len(F), "foodPick", len(Fp), "selected", len(sel))
for i, r in enumerate(sel, 1):
    print(i, r["code"], r["label"], r["nums"], r["disc"], r["cat"], r["title"][:26], "||", r["host"])
