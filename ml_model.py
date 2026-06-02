# ml_model.py

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def train_and_predict(df):
    
    if df.empty or len(df) < 50:
        return [150, 160, 170, 165, 155, 148, 152]  # fallback dummy values

    data = df['aqi'].values.reshape(-1, 1)
    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(data)

    # Create sequences
    X = []
    for i in range(24, len(scaled_data)):
        X.append(scaled_data[i-24:i, 0])
    if not X:
        return [150] * 7
    X = np.array(X)
    X = X.reshape((X.shape[0], X.shape[1], 1))

    y = scaled_data[24:]

    # LSTM model
    model = Sequential()
    model.add(LSTM(50, return_sequences=True, input_shape=(24, 1)))
    model.add(LSTM(50))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    model.fit(X, y, epochs=5, batch_size=32, verbose=0)  # reduced epochs for speed

    # Predict next 168 hours (7 days), then average to daily
    inputs = scaled_data[-24:].copy()
    predictions = []
    for _ in range(168):
        x_input = inputs.reshape((1, 24, 1))
        pred = model.predict(x_input, verbose=0)
        predictions.append(pred[0, 0])
        inputs = np.append(inputs[1:], pred)

    predictions = scaler.inverse_transform(np.array(predictions).reshape(-1, 1))
    daily_preds = [round(float(np.mean(predictions[i:i+24]))) for i in range(0, 168, 24)]

    return daily_preds


   

from xgboost import XGBRegressor

def train_and_predict(df):
    if df.empty or len(df) < 50:
        return [150, 160, 170, 165, 155, 148, 152]

    df = df.copy()
    df = df.sort_index()  # ensure time order
    df['aqi'] = df['aqi'].astype(float)

    # Create lag features (last 24 hours)
    for lag in range(1, 25):
        df[f'lag_{lag}'] = df['aqi'].shift(lag)

    df = df.dropna()

    X = df[[col for col in df.columns if 'lag_' in col]]
    y = df['aqi']

    model = XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
    model.fit(X, y)

    # Forecast next 7 days
    last_features = X.iloc[-1].values
    preds = []
    current = last_features.copy()

    for _ in range(168):  # 7 days hourly
        pred = model.predict(current.reshape(1, -1))[0]
        preds.append(pred)
        current = np.roll(current, -1)
        current[-1] = pred

    daily_preds = [round(np.mean(preds[i:i+24])) for i in range(0, 168, 24)]
    return daily_preds