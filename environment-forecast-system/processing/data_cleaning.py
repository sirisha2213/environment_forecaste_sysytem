import pandas as pd

file_path = r"C:\Users\ANUSHA\OneDrive\Desktop\environment-forecast-system\data\environment_data.csv"

df = pd.read_csv(file_path)

df['timestamp'] = pd.to_datetime(df['timestamp'])

df = df.ffill()

df['hour'] = df['timestamp'].dt.hour
df['day'] = df['timestamp'].dt.day

clean_file = "data/clean_environment_data.csv"

df.to_csv(clean_file, index=False)

print("Cleaned data saved.")