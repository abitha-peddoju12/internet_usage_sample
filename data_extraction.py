import pandas as pd
import matplotlib.pyplot as plt

# Load your dataset (update path if needed)
df = pd.read_csv("sample_energy.csv", parse_dates=['timestamp'])

# Print basic preview
print(df.head())

# Extract time components
df['hour'] = df['timestamp'].dt.hour
df['date'] = df['timestamp'].dt.date

# --- PIE CHART: Total data used per device ---
device_data = df.groupby('device')['data_mb'].sum()

# Display the grouped result
print(device_data)

# Plot pie chart
plt.figure(figsize=(8, 6))
plt.pie(device_data, labels=device_data.index, autopct='%1.1f%%', startangle=90)
plt.title("Total Data Usage by Device")
plt.axis('equal')  # Equal aspect ratio ensures a circular pie
plt.show()
