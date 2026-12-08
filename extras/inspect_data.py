import json
from collections import Counter

m = json.load(open("dll_matches.json"))
print(len(m), "matches")
print(sorted(m[0].keys()))
print("UGo types:", Counter(g["Ty"] for x in m for g in x.get("UGo", [])))
print("OGo types:", Counter(g["Ty"] for x in m for g in x.get("OGo", [])))
print(json.dumps(m[0], indent=1, ensure_ascii=False)[:2000])