from fastapi import FastAPI, HTTPException
import logging

# Services
from app.services.data_fetch import fetch_stock_data
from app.services.data_clean import clean_data
from app.services.data_features import add_features
from app.services.data_models import predict_signal
from app.services.alerts import send_alert

# Routers
from app.api.routes import router
from app.api.backtest_routes import router as backtest_router

# Scheduler
from apscheduler.schedulers.background import BackgroundScheduler


app = FastAPI(title="Stock & ETF Signal Backend")
logger = logging.getLogger("uvicorn.error")

# Include routers
app.include_router(router)
app.include_router(backtest_router)


# -----------------------------
# Home
# -----------------------------
@app.get("/")
def home():
    return {"message": "Stock Signal Backend Running"}


# -----------------------------
# Test Ticker
# -----------------------------
@app.get("/test-ticker")
def test_ticker(ticker: str):
    try:
        df = fetch_stock_data(ticker)
        df = clean_data(df)
        features = add_features(df)

        return {
            "ticker": ticker,
            "rows_fetched": len(df),
            "columns": list(features.columns)
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# -----------------------------
# Stock Data
# -----------------------------
@app.get("/stock/{symbol}")
def get_stock_data(symbol: str):
    try:
        df = fetch_stock_data(symbol)
        df = clean_data(df)
        df = add_features(df)

        if df.empty:
            raise HTTPException(
                status_code=404,
                detail=f"No processed data available for {symbol}"
            )

        if "Date" in df.columns:
            df["Date"] = df["Date"].astype(str)

        return df.tail(5).to_dict(orient="records")

    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))

    except Exception as e:
        logger.exception(e)
        raise HTTPException(status_code=500, detail="Internal server error")


# -----------------------------
# Prediction + Alert
# -----------------------------
@app.get("/predict/{symbol}")
def predict_stock(symbol: str):
    try:
        prediction = predict_signal(symbol)

        # Trigger alert
        send_alert(
            prediction["ticker"],
            prediction["signal"],
            prediction["price"]
        )

        return prediction

    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

    except Exception as e:
        logger.exception(e)
        raise HTTPException(status_code=500, detail=str(e))


# -----------------------------
# Scheduler Setup
# -----------------------------
scheduler = BackgroundScheduler()

def auto_signal_check():
    print(predict_signal("TCS.NS"))


@app.on_event("startup")
def start_scheduler():
    scheduler.add_job(auto_signal_check, "interval", minutes=5)
    scheduler.start()


@app.on_event("shutdown")
def shutdown_scheduler():
    scheduler.shutdown()