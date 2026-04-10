import subprocess

print("Running data streaming...")
subprocess.run(["python", "ingestion/data_stream.py"])

print("Cleaning data...")
subprocess.run(["python", "processing/data_cleaning.py"])

print("Training forecasting model...")
subprocess.run(["python", "models/arima_model.py"])

print("Pipeline completed.")