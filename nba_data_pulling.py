import time
import pandas as pd
from nba_api.stats.endpoints import leaguedashplayerclutch, leaguedashplayerstats

seasons = [f"{y}-{str(y+1)[-2:]}" for y in range(2016, 2026)]
frames = []

for s in seasons:
    clutch = leaguedashplayerclutch.LeagueDashPlayerClutch(
        season=s, clutch_time="Last 5 Minutes", ahead_behind="Ahead or Behind",
        point_diff=5, per_mode_detailed="Totals", timeout=60,
    ).get_data_frames()[0]
    time.sleep(2)

    base = leaguedashplayerstats.LeagueDashPlayerStats(
        season=s, per_mode_detailed="Totals", timeout=60,
    ).get_data_frames()[0]
    time.sleep(2)

    adv = leaguedashplayerstats.LeagueDashPlayerStats(
        season=s, per_mode_detailed="Totals",
        measure_type_detailed_defense="Advanced", timeout=60,
    ).get_data_frames()[0]
    time.sleep(2)

    clutch = clutch[["PLAYER_ID", "PLAYER_NAME", "GP", "MIN", "FGM", "FGA",
                 "FG3M", "FG3A", "FTM", "FTA", "PTS", "AST", "TOV"]]
    clutch = clutch.add_prefix("CL_").rename(columns={"CL_PLAYER_ID": "PLAYER_ID",
                                                     "CL_PLAYER_NAME": "PLAYER_NAME"})
    base = base[["PLAYER_ID", "TEAM_ABBREVIATION", "AGE", "GP", "MIN", "FGA",
             "FG3M", "FG3A", "FTM", "FTA", "PTS", "FT_PCT", "FG3_PCT",
             "AST", "TOV"]].add_prefix("RS_")
    base = base.rename(columns={"RS_PLAYER_ID": "PLAYER_ID"})
    adv = adv[["PLAYER_ID", "TS_PCT", "USG_PCT"]].add_prefix("RS_")
    adv = adv.rename(columns={"RS_PLAYER_ID": "PLAYER_ID"})

    df = clutch.merge(base, on="PLAYER_ID").merge(adv, on="PLAYER_ID")
    df["SEASON"] = s
    frames.append(df)
    print("done", s, len(df))

all_df = pd.concat(frames, ignore_index=True)
all_df["CL_TS_PCT"] = all_df["CL_PTS"] / (2 * (all_df["CL_FGA"] + 0.44 * all_df["CL_FTA"]))
all_df.to_csv("clutch_all_seasons.csv", index=False)


