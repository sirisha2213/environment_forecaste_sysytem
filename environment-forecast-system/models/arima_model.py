import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

# correct file path
file_path = "data/clean_environment_data.csv"

# read cleaned dataset
df = pd.read_csv(file_path)

# train ARIMA model
model = ARIMA(df["temperature"], order=(1,1,1))
model_fit = model.fit()

# forecast next 5 values
forecast = model_fit.forecast(steps=5)

print("Future Temperature Forecast:")
print(forecast)