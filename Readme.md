# Time Series Forecasting System

## Objective
Forecast next 8 weeks sales for each state using historical sales data.

## Models Implemented
- ARIMA
- Prophet
- XGBoost

## Best Model
Prophet achieved lowest RMSE.

## Features
- Missing value handling
- Missing date handling
- Forecast comparison
- RMSE/MAE evaluation
- FastAPI endpoint

## API Run Command

```bash
uvicorn api:app --reload

API Endpoint
http://127.0.0.1:8000/forecast

## Future Enhancements
- Implement LSTM-based deep learning forecasting after TensorFlow compatibility support for Python 3.14.
- Extend forecasting to all states dynamically through API parameters.
- Deploy API on cloud platforms such as Render or AWS.