import pandas as pd
import random

# Set random seed for reproducibility
random.seed(42)

# Create synthetic traffic dataset
rows = 10000

traffic_volume = [random.randint(100, 1000) for _ in range(rows)]
average_speed = [random.randint(10, 80) for _ in range(rows)]
weather = [random.choice(["Clear", "Rain", "Fog"]) for _ in range(rows)]
hour = [random.randint(0, 23) for _ in range(rows)]
day = [random.choice(["Weekday", "Weekend"]) for _ in range(rows)]

# Create congestion label
congestion = []

for i in range(rows):
    if (
        traffic_volume[i] > 700
        or average_speed[i] < 30
        or weather[i] != "Clear"
    ):
        congestion.append("High")
    else:
        congestion.append("Low")

# Create DataFrame
df = pd.DataFrame({
    "TrafficVolume": traffic_volume,
    "AverageSpeed": average_speed,
    "Weather": weather,
    "Hour": hour,
    "Day": day,
    "Congestion": congestion
})

# Convert categorical values into numbers
df["Weather"] = df["Weather"].map({
    "Clear": 0,
    "Rain": 1,
    "Fog": 2
})

df["Day"] = df["Day"].map({
    "Weekday": 0,
    "Weekend": 1
})

df["Congestion"] = df["Congestion"].map({
    "Low": 0,
    "High": 1
})

# Save dataset
df.to_csv("traffic_data.csv", index=False)

print("Traffic dataset created successfully!")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
