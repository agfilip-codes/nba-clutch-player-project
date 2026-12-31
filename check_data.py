import time
import pandas as pd
from nba_api.stats.endpoints import leaguedashplayerclutch, leaguedashplayerstats


df = pd.read_csv("clutch_all_seasons.csv")
print(df["CL_MIN"].describe())
print(df["CL_FGA"].describe())

df = pd.read_csv("clutch_all_seasons.csv")
df["year"] = df["SEASON"].str[:4].astype(int)
df["attempts"] = df["CL_FGA"] + 0.44 * df["CL_FTA"]

for c in [5, 10, 15, 20, 30, 40, 50]:
    d = df[df["attempts"] >= c]
    nxt = d.assign(year=d["year"] + 1)
    m = d.merge(nxt, on=["PLAYER_ID", "year"], suffixes=("", "_prev"))
    r = m["CL_TS_PCT"].corr(m["CL_TS_PCT_prev"])
    print(f"cutoff {c}: rows={len(d)}, season-to-season r={r:.2f}")


d = df[(df["CL_FGA"] + 0.44 * df["CL_FTA"]) >= 40]
print(d["CL_TS_PCT"].corr(d["RS_TS_PCT"]))

print("Length of data is " + str(len(d)))
print(d.isna().sum())

d.to_csv("clutch_all_seasons_filtered.csv", index=False)
print(d.tail())

d = df[(df["CL_FGA"] + 0.44 * df["CL_FTA"]) >= 40]
print(d["PLAYER_ID"].nunique(), len(d))

print(d.duplicated(['PLAYER_ID', 'SEASON']).sum())