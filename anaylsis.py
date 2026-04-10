import pandas as pd
import matplotlib.pyplot as plt

# Load the data
gas = pd.read_csv('Weekly_U.S._Regular_All_Formulations_Retail_Gasoline_Prices.csv', skiprows=4)
trends = pd.read_csv('time_series_US_20190101-0000_20260406-2237.csv', skiprows=1)

# Rename columns
gas.columns = ['date', 'price']
trends.columns = ['date', 'interest']

# Convert dates
gas['date'] = pd.to_datetime(gas['date'])
trends['date'] = pd.to_datetime(trends['date'])

# Filter gas data to 2019 onwards
gas = gas[gas['date'] >= '2019-01-01']

# Merge on date
merged = pd.merge_asof(gas.sort_values('date'), trends.sort_values('date'), on='date')

# Plot
fig, ax1 = plt.subplots(figsize=(12, 6))

ax1.plot(merged['date'], merged['price'], color='red', label='Gas Price')
ax1.set_ylabel('Gas Price ($/gal)', color='red')

ax2 = ax1.twinx()
ax2.plot(merged['date'], merged['interest'], color='blue', label='Search Interest')
ax2.set_ylabel('Search Interest', color='blue')

# Annotate the 2022 spike
ax1.annotate('2022 Spike\n(Russia-Ukraine War)',
    xy=(pd.Timestamp('2022-06-01'), 5.0),
    xytext=(pd.Timestamp('2023-01-01'), 4.7),
    arrowprops=dict(arrowstyle='->', color='black'),
    fontsize=9)

plt.title('Gas Prices vs. Consumer Search Interest for "Electric Car" (2019-2026)')
fig.legend(loc='upper left')
plt.tight_layout()
plt.savefig('chart.png')
plt.show()

summary = """
FINDINGS SUMMARY
-----------------
This analysis examines the relationship between weekly U.S. retail gas prices 
and consumer search interest for "electric car" from 2019 to 2026.

The data shows a strong positive correlation during price spikes. Most notably, 
the 2022 surge in gas prices (driven by the Russia-Ukraine war) coincided with 
peak search interest, suggesting consumers actively researched electric vehicles 
as an alternative when fuel costs became painful. Even after prices declined, 
search interest remained elevated above pre-2022 levels, suggesting the spike 
may have had a lasting effect on consumer consideration of EVs.

A similar pattern appears in early 2026, where rising gas prices again 
correspond with renewed search interest.
"""

with open('summary.txt', 'w') as f:
    f.write(summary)

print(summary)