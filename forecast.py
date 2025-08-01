import pandas as pd
import matplotlib.pyplot as plt

# Function to load data (you can modify path)
def loaddata(path="sample_usage.csv"):
    df = pd.read_csv(path, parse_dates=['timestamp'])
    df['hour'] = df['timestamp'].dt.hour
    df['day'] = df['timestamp'].dt.day_name()
    df['date'] = df['timestamp'].dt.date
    return df

# Function to plot pie chart for device-wise data usage
def plot_pie_chart_by_device(df):
    device_group = df.groupby('device')['data_mb'].sum()
    print("Total MBs by Device:\n", device_group)

    plt.figure(figsize=(8, 6))
    plt.pie(device_group, labels=device_group.index, autopct='%1.1f%%', startangle=90)
    plt.title("Device-wise Total Data Usage (in MB)")
    plt.axis('equal')  # Ensures a perfect circle
    plt.show()

# Main call (if running as script or Jupyter cell)
if __name__ == "__main__":
    df = loaddata("sample_usage.csv")  # Make sure this file has 'device' and 'data_mb' columns
    plot_pie_chart_by_device(df)
