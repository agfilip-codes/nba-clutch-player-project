# NBA Clutch Shooting Prediction

How much of a player's clutch shooting efficiency (TS%) can be predicted from how he plays outside clutch time? PSTAT 131 final project, in R (tidymodels) and Python for data pulling.

## Data
737 player-seasons, 2016-17 to 2025-26, pulled from NBA.com stats with nba_api in Python. Predictors exclude clutch-time stats to avoid overlap (except usage rate).

## Results
- Clutch TS% is mostly noise (season-to-season r = 0.19)
- Non-clutch TS% was the only strong predictor
- The best models beat a mean-only baseline by about 2 to 5.5%

## Files
- NBA-Clutch-Player-Project.pdf: full report (start here)
- NBA Clutch Player Project.Rmd: analysis code
- nba_data_pulling.py, check_data.py: data collection and filtering
- clutch_all_seasons_filtered.csv: final dataset
- codebook.txt: variable definitions
- models/: saved tuning results
