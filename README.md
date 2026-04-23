# Trading Bot – Binance Testnet CLI

##  Overview
This project is a Python-based CLI trading bot that places MARKET, LIMIT, and STOP-LIMIT orders on Binance Testnet.

It is designed with a clean, modular architecture, proper logging, input validation, and an enhanced CLI user experience.

---

## ✨ Features

- Place MARKET orders
- Place LIMIT orders
- Place STOP-LIMIT orders (Bonus Feature)
- Supports both BUY and SELL
- CLI-based interaction using argparse
- Enhanced CLI output using Rich (tables, colors)
- Smart price validation based on live market price
- Structured logging (requests, responses, errors)
- Exception handling for invalid input and API failures

---

## Project Structure

trading_bot/
│
├── bot/
│ ├── client.py # Binance API client wrapper
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation + smart price checks
│ ├── logging_config.py # Logging setup
│
├── cli.py # CLI entry point
├── logs/ # Log files
├── requirements.txt
└── README.md

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your_repo_url>
cd trading_bot
2. Create virtual environment
python -m venv venv
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
🔐 Environment Variables

Create a .env file in the root directory:

BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key

▶Usage
MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
STOP-LIMIT Order (Bonus)
python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.001 --price 78000 --stop-price 79000
Sample Output
Order Summary
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

📦Order Response
Order ID: 8662089
Status: FILLED
Executed Qty: 0.00100000

✅ Order executed successfully
📝 Logging

Logs are stored in:

logs/trading_bot.log

Each log includes:

API request details
API response data
Error messages (if any)
⚠️ Assumptions & Notes
🔹 Futures Testnet Limitation

The original requirement specifies Binance Futures Testnet (USDT-M).

However, due to regional/API access restrictions, generating and using Futures Testnet API keys was not possible in this environment.

🔹 Solution

To ensure full functionality and demonstrate the required concepts, the implementation uses:

👉 Binance Spot Testnet API (https://testnet.binance.vision)

🔹 Compatibility Note

The architecture is designed to be fully compatible with Futures API.

Switching to Futures requires only minimal changes:

# Replace:
client.create_order(...)

# With:
client.futures_create_order(...)
🔹 Key Takeaway

This project focuses on:

API integration
CLI design
validation and error handling
structured logging
clean architecture

All of which are directly transferable to Binance Futures Testnet.

Key Learnings
Working with external APIs
CLI application development
Modular project structure
Logging and debugging practices
Handling real-world constraints (API limits, validation rules)

📌 Conclusion

This project demonstrates a production-style approach to building a trading bot, with emphasis on clean code, usability, and robustness.