# Crypto Portfolio Tracker
 
A command-line application for tracking cryptocurrency buy/sell transactions, calculating portfolio balance with live market prices, and computing realized profit and loss (P&L) using average-cost accounting.
 
## Features
 
- **Transaction logging** — record buy and sell operations with coin name, price, quantity, and timestamp
- **Persistent storage** — all transactions are saved to a local JSON file and reloaded on startup
- **Live balance view** — current holdings valued against real-time prices pulled from the Binance API
- **Realized P&L tracking** — profit/loss on closed positions calculated using average-cost basis
- **Portfolio statistics** — total transactions, buy/sell counts, and total amount invested
- **Transaction deletion** — remove a transaction by ID
- **Input validation** — numeric inputs are validated and must be greater than zero; invalid entries are rejected with a retry prompt
## How it works
 
Each transaction is stored as a record with an auto-incrementing ID, operation type (`BUY`/`SELL`), coin name, price, quantity, and timestamp. On startup, existing transactions are loaded from `portfolio.json`; new transactions are appended and saved immediately after confirmation.
 
Balance is calculated by summing quantities per coin across all transactions, then valuing the current holdings using live prices fetched from Binance's public ticker API.
 
Realized P&L is calculated using average-cost accounting: each `BUY` adds to a coin's running cost basis, and each `SELL` closes out a portion of that position at the current average entry price, recording the resulting profit or loss.
 
## Project structure
 
```
├── main.py          # entry point — menu loop and user interaction
├── storage.py        # JSON persistence (load/save portfolio)
├── transactions.py   # buy/sell logic, input validation, confirmation, delete
├── api.py             # live price lookup via Binance API
├── views.py           # transaction table and balance display
└── pnl.py              # P&L calculation and statistics
```