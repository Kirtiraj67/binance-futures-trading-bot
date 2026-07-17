# Binance Futures Testnet Trading Bot

A simple Python-based trading bot that connects with the Binance Futures Testnet (USDT-M) and allows users to place MARKET and LIMIT orders through a command-line interface.

The main goal of this project is to demonstrate how a trading application can interact with an exchange API, validate user inputs, handle errors, and maintain proper logs for every API request and response.

---

## 🚀 Features

- Place MARKET orders instantly
- Place LIMIT orders with custom prices
- Supports both BUY and SELL operations
- Command-line based user interaction
- Input validation before placing orders
- Secure API key handling using environment variables
- Detailed logging of API requests, responses, and errors
- Exception handling for invalid inputs and API failures

---

## 🛠️ Technologies Used

- Python 3.x
- Binance Futures Testnet API
- python-binance
- Requests
- python-dotenv

---

## 📂 Project Structure
rading_bot/
│
├── bot/
│ ├── client.py # Handles Binance API communication
│ ├── orders.py # Contains order placement functions
│ ├── validators.py # Validates user inputs
│ ├── config.py # Loads configuration and API details
│ └── logging_config.py # Manages application logging
│
├── logs/
│ └── trading.log # Stores API activity logs
│
├── cli.py # Main command-line application
├── requirements.txt # Required Python packages
├── README.md # Project documentation
└── .gitignore # Prevents sensitive files from uploading


---

# ⚙️ Setup Instructions

## 1. Clone the Repository

```bash
git clone https://github.com/Kirtiraj67/binance-futures-trading-bot
cd binance-futures-trading-bot
2. Install Required Packages

Install all dependencies using:

pip install -r requirements.txt
3. Configure Binance API Keys

Create a file named:

.env

in the project root directory.

Add your Binance Futures Testnet API credentials:

API_KEY=your_api_key
API_SECRET=your_api_secret

The .env file is kept private and should never be uploaded to GitHub.

▶️ How to Run
Check Available Commands
python cli.py --help
Place a MARKET Order

Example:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

The bot will:

Validate the input
Send the order request to Binance
Display the order details
Store the API response in logs
Place a LIMIT Order

Example:

python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000

For LIMIT orders, the price parameter is required.

📌 Sample Output
========== ORDER SUMMARY ==========

Symbol     : BTCUSDT
Side       : BUY
Type       : LIMIT
Quantity   : 0.001
Price      : 60000

===================================

Order Placed Successfully!

Order ID      : 22240366930
Status        : NEW
Executed Qty  : 0.0000
Average Price : Not executed yet
📝 Logging

The application automatically records:

API requests
API responses
Successful orders
Failed requests
Error messages

Logs are stored inside:

logs/trading.log
🔒 Error Handling

The bot handles different types of errors, including:

Invalid trading symbol
Incorrect BUY/SELL input
Invalid order type
Wrong quantity values
Missing price for LIMIT orders
Binance API errors
Network failures
💡 Assumptions
This project is built only for Binance Futures Testnet.
No real money is involved.
Orders are executed using demo funds.
The application is designed for USDT-M Futures trading.
API credentials are stored securely using environment variables.
🔮 Future Improvements

Some possible improvements:

Add order tracking after execution
Add order cancellation feature
Add Stop-Limit order support
Add a web-based dashboard
Add automated trading strategies
👨‍💻 Author

Kirti RAJ


T
