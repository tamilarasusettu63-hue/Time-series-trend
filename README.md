# Time-series trend

## What I did
Analysed 12 months of daily sample sales with pandas: converted dates with `pd.to_datetime`, used `.dt` for date parts, set a date index, calculated 7-day and 30-day moving averages with `rolling`, monthly totals with `resample`, and month-over-month change with `shift`. I also compared average sales by weekday.

## Files
- `daily_sales.csv` the data (sample)
- `analysis.py` the code
- `results.txt` the output
- `trend-chart.png` the charts
- `findings.md` what I found
- `screenshots/` my screenshots of running the code

## How to run
`pip install -r requirements.txt` then `python analysis.py`

## Choices I made
(explain in your own words: why 7-day and 30-day averages, why resample to months, why shift for comparing months)

## One thing I would do differently
(write one thing in your own words)
