# Trading Bot – Binance Testnet CLI

## Overview

This project is a Python-based CLI trading bot that places MARKET, LIMIT, and STOP-LIMIT orders on Binance Testnet. It features a clean, modular architecture with proper logging, input validation, and an enhanced CLI user experience.

## Features

- Place MARKET, LIMIT, and STOP-LIMIT orders
- Support for both BUY and SELL orders
- CLI-based interaction using argparse
- Enhanced CLI output using Rich (tables, colors, formatting)
- Smart price validation based on live market prices
- Structured logging (requests, responses, errors)
- Exception handling for invalid input and API failures

## Project Structure

```
trading_bot/
├── bot/
│   ├── client.py           # Binance API client wrapper
│   ├── orders.py           # Order placement logic
│   ├── validators.py       # Input validation + smart price checks
│   ├── logging_config.py   # Logging setup
│   └── __init__.py
├── cli.py                  # CLI entry point
├── logs/                   # Log files directory
├── requirements.txt        # Project dependencies
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your_repo_url>
cd trading_bot
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

## Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

### STOP-LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.001 --price 78000 --stop-price 79000
```

## Sample Output

Order Summary:
```
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

Order Response:
Order ID: 8662089
Status: FILLED
Executed Qty: 0.00100000

Order executed successfully
```

## Logging

All logs are stored in `logs/trading_bot.log` and include:

- API request details
- API response data
- Error messages (if any)

## Notes

### Futures Testnet Limitation

The original requirement specified Binance Futures Testnet (USDT-M). However, due to regional/API access restrictions, Futures Testnet API keys were not available in this environment.

### Solution

To ensure full functionality and demonstrate the required concepts, this implementation uses the Binance Spot Testnet API (https://testnet.binance.vision).

### Futures Compatibility

The architecture is fully compatible with the Futures API. Switching to Futures requires only minimal changes:

```python
# Replace:
client.create_order(...)

# With:
client.futures_create_order(...)
```

All core concepts—API integration, CLI design, validation, and logging—are directly transferable to Binance Futures Testnet.

## Key Learnings

- Working with external APIs
- CLI application development
- Modular project structure design
- Logging and debugging best practices
- Handling real-world constraints (API limits, validation rules)

## Conclusion

This project demonstrates a production-style approach to building a trading bot, with emphasis on clean code, usability, and robustness.