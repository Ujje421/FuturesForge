# 🚀 Production-Grade Binance Futures Testnet Trading Bot

## Features
- Market + Limit Orders
- BUY / SELL
- Retry with Exponential Backoff
- Enhanced Interactive CLI
- Structured Logging
- Docker Support
- GitHub Actions CI

---

## Setup (Local)

pip install -r requirements.txt

Copy .env.example → .env and insert API keys.

### Run Interactive Mode
python cli.py

### Run Direct Mode
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001

---

## Docker

docker build -t trading-bot .
docker run --env-file .env trading-bot

---

Logs stored in logs/trading_bot.log
