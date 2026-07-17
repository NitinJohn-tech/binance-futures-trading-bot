# Binance Futures Trading Bot

A simplified Python trading bot for the **Binance Futures Demo (USDT-M)**. This application allows users to place **Market** and **Limit** orders through a command-line interface while demonstrating clean code architecture, input validation, logging, and error handling.

> **Note:** The original assignment referenced the Binance Futures Testnet endpoint (`https://testnet.binancefuture.com`). Due to DNS resolution issues during development, this project uses **Binance Demo Futures** (`https://demo-fapi.binance.com`), which provides the same Futures REST API functionality for testing and development.

---

## Features

- ✅ Place **MARKET** orders
- ✅ Place **LIMIT** orders
- ✅ Supports both **BUY** and **SELL** orders
- ✅ Command Line Interface (CLI) using `argparse`
- ✅ Input validation
- ✅ Secure API credential management using `.env`
- ✅ Logging of API requests, responses, and errors
- ✅ Structured project with separate API, order, validation, and logging modules
- ✅ Exception handling for invalid inputs, API errors, and network failures

---

## Project Structure

```text
binance-futures-trading-bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py            # Binance API wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # CLI input validation
│   └── logging_config.py    # Logging configuration
│
├── logs/
│   └── trading_bot.log
│
├── cli.py                   # CLI entry point
├── test_connection.py       # API connection test
├── .env                     # API credentials (not included)
├── .env.example             # Sample environment file
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Requirements

- Python 3.10 or later
- Binance Demo Futures account
- Binance API Key and Secret
- Internet connection

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/NitinJohn-tech/binance-futures-trading-bot.git
cd binance-futures-trading-bot
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

Example:

```env
API_KEY=your_api_key
SECRET_KEY=your_secret_key
BASE_URL=https://demo-fapi.binance.com
```

> **Never upload your actual API keys to GitHub.**

---

## Running the Application

### Test API Connection

```bash
python test_connection.py
```

Example output:

```text
Available Balance: 5000.00000000
Total Wallet Balance: 5000.00000000
Can Trade: True
```

---

### Place a MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

---

### Place a MARKET SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.002
```

---

### Place a LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 62000
```

---

## Sample Output

```text
==================================================
ORDER REQUEST
==================================================
Symbol   : BTCUSDT
Side     : SELL
Type     : MARKET
Quantity : 0.002

==================================================
ORDER EXECUTED SUCCESSFULLY
==================================================
Order ID       : 22103150069
Status         : FILLED
Executed Qty   : 0.0020
Average Price  : 63904.300000
==================================================
```

---

## Logging

All API requests, responses, and errors are recorded in:

```text
logs/trading_bot.log
```

Example:

```text
2026-07-17 10:14:22 | INFO | Market Order Request: {...}
2026-07-17 10:14:23 | INFO | Market Order Response: {...}

2026-07-17 10:18:40 | INFO | Limit Order Request: {...}
2026-07-17 10:18:41 | INFO | Limit Order Response: {...}
```

---

## Error Handling

The application handles:

- Invalid CLI arguments
- Invalid order side
- Invalid order type
- Missing price for LIMIT orders
- Invalid quantity values
- Network failures
- Binance API errors
- Authentication failures
- Timestamp synchronization issues
- HTTP request exceptions

---

## Assumptions

- The application is intended for **Binance Demo Futures (USDT-M)**.
- Users have generated valid API credentials before running the application.
- A demo futures account is funded before placing orders.
- Internet connectivity is available during execution.

---

## Technologies Used

- Python 3
- Requests
- python-dotenv
- argparse
- logging
- HMAC SHA256 Authentication
- Binance Futures REST API

---

## Future Improvements

- Stop-Limit Order support
- Interactive CLI menu
- Exchange Info validation (minimum quantity, tick size, step size)
- Real-time market data using WebSockets
- Lightweight GUI using Tkinter or Streamlit
- Unit tests with pytest

---

## Author

**Nitin John**

GitHub: https://github.com/NitinJohn-tech

Python Developer | Binance Futures Trading Bot
