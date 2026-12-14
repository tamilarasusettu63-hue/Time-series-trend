import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. Load and convert dates
df = pd.read_csv("daily_sales.csv")
df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["weekday"] = df["date"].dt.day_name()

# 2. Date index for time series
ts = df.set_index("date")["sales_inr"]

# 3. Moving averages (rolling)
ma7 = ts.rolling(7).mean()
ma30 = ts.rolling(30).mean()

# 4. Monthly totals (resample). "ME" = month end (older pandas versions use "M")
try:
    monthly = ts.resample("ME").sum()
except ValueError:
    monthly = ts.resample("M").sum()

# 5. Month-over-month change with shift
m = monthly.to_frame("sales")
m["previous_month"] = m["sales"].shift(1)
m["mom_change_pct"] = ((m["sales"] - m["previous_month"]) / m["previous_month"] * 100).round(1)
m.index = m.index.strftime("%Y-%m")

# 6. Day-of-week pattern
dow_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
dow = df.groupby("weekday")["sales_inr"].mean().reindex(dow_order).round(0)

out = "MONTHLY SALES AND MONTH-OVER-MONTH CHANGE\n" + m.to_string() + "\n\nAVERAGE DAILY SALES BY WEEKDAY\n" + dow.to_string() + "\n"
first3, last3 = monthly.iloc[:3].mean(), monthly.iloc[-3:].mean()
out += f"\nAverage monthly sales, first 3 months: Rs {first3:,.0f}\nAverage monthly sales, last 3 months:  Rs {last3:,.0f}\nGrowth: {(last3/first3-1)*100:.1f}%\n"
open("results.txt", "w").write(out); print(out)

# 7. Charts
fig, ax = plt.subplots(2, 1, figsize=(11, 8))
ts.plot(ax=ax[0], color="#d1d5db", label="Daily")
ma7.plot(ax=ax[0], color="#059669", label="7-day average")
ma30.plot(ax=ax[0], color="#064e3b", linewidth=2.5, label="30-day average")
ax[0].set_title("Daily sales with moving averages"); ax[0].set_ylabel("Sales (Rs)"); ax[0].set_xlabel(""); ax[0].legend()
(monthly / 1e5).plot.bar(ax=ax[1], color="#059669")
ax[1].set_xticklabels(m.index, rotation=45); ax[1].set_title("Monthly sales (Rs lakh)"); ax[1].set_xlabel("")
for a in ax: a.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig("trend-chart.png", dpi=120)
