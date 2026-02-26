import os
import yfinance as yf
import pandas as pd
import numpy as np
import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

os.makedirs("models", exist_ok=True)

stocks = [
    "RELIANCE.NS",
    "HDFCBANK.NS",
    "TCS.NS",
    "INFY.NS"
]

for ticker in stocks:
    print(f"Training model for {ticker}")

    data = yf.download(ticker, start="2015-01-01", progress=False)

    if data.empty:
        print(f"No data for {ticker}")
        continue

    # ✅ FEATURES (MATCH data_features.py EXACTLY)

    # Return
    data["Return"] = data["Close"].pct_change()

    # Moving Averages
    data["MA20"] = data["Close"].rolling(window=20).mean()
    data["MA50"] = data["Close"].rolling(window=50).mean()

    # Volatility
    data["Volatility"] = data["Return"].rolling(window=20).std()

    # Volume Change
    data["Volume_Change"] = data["Volume"].pct_change()

    # RSI
    delta = data["Close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    data["RSI"] = 100 - (100 / (1 + rs))

    # 🎯 TARGET
    data["Future_Return"] = data["Close"].shift(-5) / data["Close"] - 1
    data["Signal"] = np.where(
        data["Future_Return"] > 0.02, 1,
        np.where(data["Future_Return"] < -0.02, -1, 0)
    )

    data.dropna(inplace=True)

    # ✅ FEATURE LIST (MUST MATCH API)
    features = ["Return", "MA20", "MA50", "Volatility", "Volume_Change", "RSI"]

    X = data[features]
    y = data["Signal"]

    split = int(len(data) * 0.8)
    X_train = X[:split]
    y_train = y[:split]

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )
    model.fit(X_train_scaled, y_train)

    # 💾 SAVE ARTIFACTS
    pickle.dump(model, open(f"models/{ticker}_model.pkl", "wb"))
    pickle.dump(scaler, open(f"models/{ticker}_scaler.pkl", "wb"))
    pickle.dump(features, open(f"models/{ticker}_features.pkl", "wb"))

    print(f"{ticker} model saved")

print("🎉 All models trained successfully")
