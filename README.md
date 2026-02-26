# 📈 Stock & ETF Signal Backend — Milestone 3

This repository contains the implementation of **Milestone 3** of the **AI-Powered Stock & ETF Signal Generation Platform**.

This backend system generates AI-powered trading signals for Stocks and ETFs using Machine Learning models. It supports historical backtesting, performance comparison, and real-time alert generation via REST APIs.

Focus: **Backtesting Engine & Real-Time Alerts**

---

## 🚀 Features Implemented

* 🔹 ML Signal Prediction API
* 🔹 Historical Backtesting Engine
* 🔹 Strategy vs Market Comparison
* 🔹 Real-Time Alert System
* 🔹 Automated Signal Scheduler
* 🔹 FastAPI REST Backend

---

## 🏗️ Tech Stack

* Python
* FastAPI
* Scikit-Learn
* Pandas / NumPy
* Yahoo Finance API
* APScheduler

---

## 📊 Backtesting

Evaluates ML model trading performance against market returns.

**Metrics Generated:**

* Market Return %
* Strategy Return %
* Outperformance %

---

## 🚨 Alerts

Alerts trigger whenever prediction signals are generated.

**Example Alert:**

```
🚨 STOCK ALERT 🚨
Ticker : TCS.NS
Signal : BUY
Price : ₹2647.69
```

---

## 📂 Project Structure

```
app/
├── api/
│   ├── routes.py
│   └── backtest_routes.py
│
├── services/
│   ├── data_fetch.py
│   ├── data_clean.py
│   ├── data_features.py
│   ├── data_models.py
│   ├── backtesting.py
│   └── alerts.py
```

---

## ▶️ Run Locally

```bash
git clone https://github.com/G-Gowthamr/stock-etf-signal-backend-milestone3.git
cd stock-etf-signal-backend-milestone3

python -m venv venv
```

**Activate Virtual Environment**

Windows:

```bash
venv\Scripts\activate
```

Mac / Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run FastAPI server:

```bash
python -m uvicorn app.main:app --reload
```

---

## 🔗 API Endpoints

| Endpoint           | Description             |
| ------------------ | ----------------------- |
| /predict/{symbol}  | Generate trading signal |
| /backtest/{symbol} | Run strategy backtest   |
| /stock/{symbol}    | Processed stock data    |
| /test-ticker       | Validate ticker         |

---

## 📌 Example API Response

**Request**

```
GET /predict/TCS.NS
```

**Response**

```json
{
  "ticker": "TCS.NS",
  "signal": "BUY",
  "price": 2647.69,
  "confidence": 0.87
}
```

---

## 🎓 Academic Context

Developed as part of:

**AI-Powered Stock & ETF Signal Generation Platform**

Milestone 3 Implementation includes:

* Backtesting
* Alerts
* Monitoring

---

## 👨‍💻 Author

**Gowtham R**
Pre-Final Year Engineering Student
CMR Institute of Technology
Specialization: AI & Data Engineering

---

## 🧭 .gitignore

Create a `.gitignore` file and add:

```
venv/
__pycache__/
*.pyc
data/raw/
data/processed/
```

---
