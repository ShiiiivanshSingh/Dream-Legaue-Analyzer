import requests, json, csv, time

URL = "https://st.cf.api.ftpub.net/StatsTracker_Frontline"
TID = "m4521h31"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:161.0) Gecko/20100101 Firefox/161.0",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/json",
    "Origin": "https://tracker.ftgames.com",
    "Referer": "https://tracker.ftgames.com/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "cross-site",
}

def post(body):
    r = requests.post(URL, json=body, headers=HEADERS, timeout=30)
    if r.status_code != 200:
        print("HTTP", r.status_code, r.text[:200])
        return None
    return r.json()

def find(obj, key):
    """find first value for key anywhere in the response"""
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        for v in obj.values():
            f = find(v, key)
            if f is not None:
                return f
    elif isinstance(obj, list):
        for v in obj:
            f = find(v, key)
            if f is not None:
                return f
    return None

sig = lambda m: json.dumps(m, sort_keys=True)

# page 1
d1 = post({"analytics": {"idx": None},
           "queryData": {"hideOpponentName": TID, "TId": TID},
           "queryType": "AWSGetUserData"})
ITS = d1["ITs"]
matches = list(d1["Matches"]["results"])
lek = d1["Matches"].get("LEK")
seen = {sig(m) for m in matches}
print("page 1:", len(matches), "of", d1["Pla"], "LEK:", lek)

# next pages
page = 1
while lek:
    page += 1
    d = post({"analytics": {"origin": 0},
              "queryData": {"ITs": ITS, "LIM": 10, "MTm": str(lek), "TId": TID},
              "queryType": "AWSGetMatchHistory"})
    if not d:
        break
    if page == 2:
        with open("page2_debug.json", "w") as f:
            json.dump(d, f, indent=2, ensure_ascii=False)
    res = find(d, "results") or []
    new = [m for m in res if sig(m) not in seen]
    if not new:
        print("no new matches, stopping")
        break
    for m in new:
        seen.add(sig(m))
    matches += new
    lek = find(d, "LEK")
    print(f"page {page}: total {len(matches)}  next LEK: {lek}")
    time.sleep(0.5)

with open("dll_matches.json", "w") as f:
    json.dump(matches, f, indent=2, ensure_ascii=False)

cols = ["TNL", "TNS", "UserPossession", "OpponentPossession", "UserShots",
        "OpponentShots", "UserShotsOnTarget", "UserCorners", "TTL"]
with open("dll_matches.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols + ["user_goals", "opp_goals"])
    for m in matches:
        w.writerow([m.get(c) for c in cols] + [len(m.get("UGo", [])), len(m.get("OGo", []))])
print("saved", len(matches), "matches")