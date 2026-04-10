import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\ANUSHA\OneDrive\Desktop\environment-forecast-system\data\environment_data.csv"

df = pd.read_csv(file_path)

st.title("Environmental Data Forecast Dashboard")

st.subheader("Temperature Trend")

st.line_chart(df['temperature'])

st.subheader("Humidity Trend")

st.line_chart(df['humidity'])

st.subheader("Air Quality Trend")

st.line_chart(df['air_quality'])