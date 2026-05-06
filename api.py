from fastapi import FastAPI
import pandas as pd
from prophet import Prophet

app = FastAPI()

# -----------------------------
# Load and prepare data
# -----------------------------
df = pd.read_csv(r"C:\Users\ASUS\Downloads\forecast_project\data.csv")

df['Total'] = (
    df['Total']
    .astype(str)
    .str.replace(',', '', regex=False)
    .str.strip()
)
df['Total'] = pd.to_numeric(df['Total'], errors='coerce')

df['Date'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True, errors='coerce')
df = df.dropna(subset=['Date'])

df = df.sort_values('Date')
df = df[df['State'] == 'Alabama']

# prophet format
prophet_df = df[['Date', 'Total']].copy()
prophet_df.columns = ['ds', 'y']

# train prophet model
model = Prophet()
model.fit(prophet_df)

# -----------------------------
# Forecast endpoint
# -----------------------------
@app.get("/forecast")
def get_forecast():
    future = model.make_future_dataframe(periods=56)
    forecast = model.predict(future)

    result = forecast[['ds', 'yhat']].tail(56)
    return result.to_dict(orient='records')