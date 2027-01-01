import matplotlib.pyplot as plt
import pandas as pd

# clean data
df = pd.read_csv("climateData.csv")
df["new_date_format"] = pd.to_datetime(df["DATE"], format ="%Y%m%d %H:%M")
df = df[df["HPCP"] < 25399.75] # del missing data

cities = ["PHOENIX AIRPORT AZ US", "TUCSON INTERNATIONAL AIRPORT AZ US",
        "FLAGSTAFF AIRPORT AZ US", "KINGMAN AIRPORT AZ US"]
df = df[df["STATION_NAME"].isin(cities)]

# absolute precipitation count
precipitation = df[df["HPCP"] > 0].copy()
precipitation["month"] = precipitation["new_date_format"].dt.month # set month array

# count of precipitation hours
count = (precipitation.groupby(["STATION_NAME", "month"]).size()
             .unstack("STATION_NAME") # transpose
             .reindex(range(1, 13))
             .fillna(0)) # nonzero values 
sum_precipitation = (precipitation.groupby(["STATION_NAME", "month"])["HPCP"].sum()
                     .unstack("STATION_NAME")
                     .reindex(range(1, 13))
                     .fillna(0))

# legend names
legend_names = {
    "PHOENIX AIRPORT AZ US": "Phoenix",
    "TUCSON INTERNATIONAL AIRPORT AZ US": "Tucson",
    "FLAGSTAFF AIRPORT AZ US": "Flagstaff",
    "KINGMAN AIRPORT AZ US": "Kingman",
}

# plot
fig = plt.figure(figsize =(12, 12))
ax = fig.add_subplot(2, 1, 1)
ax2 = fig.add_subplot(2, 1, 2)

for station in count:
    ax.plot(count.index, count[station], label =legend_names[station])

ax.set_xticks(range(1, 13))
ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
ax.set_xlabel("Month")
ax.set_ylabel("Hours of Precipitation")
ax.set_title("Precipitation in Arizona")
ax.set_xlim([1, 12])
ax.legend(loc ='best')
ax.grid(alpha =0.2)

# make barplots showing amount of precipitaion 
sum_precipitation.rename(columns =legend_names).plot.bar(ax = ax2, width = .8)
ax2.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
ax2.set_xlabel("Month")
ax2.set_ylabel("Amount of Precipitation (mm)")
ax2.legend()
plt.savefig("PIA.pdf")
plt.show()
