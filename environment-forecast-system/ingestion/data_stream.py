import pandas as pd
import time

file_path = r"C:\Users\ANUSHA\OneDrive\Desktop\environment-forecast-system\data\environment_data.csv"

df = pd.read_csv(file_path)

print("Starting sensor data stream...\n")

for index, row in df.iterrows():
    print("Streaming:", row.to_dict())
    time.sleep(1)