"""
# Binance Futures Trading Bot (Testnet)

## Setup
1. Create Binance Futures Testnet account
2. Get API Key & Secret
3. Set environment variables:

Linux/Mac:
export BINANCE_API_KEY=your_key
export BINANCE_API_SECRET=your_secret

Windows:
set BINANCE_API_KEY=your_key
set BINANCE_API_SECRET=your_secret

4. Install dependencies:
pip install -r requirements.txt

## Run Examples

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Features
- Market & Limit Orders
- BUY/SELL support
- CLI input validation
- Logging to file
- Error handling

## Logs
Check trading_bot.log for request/response logs

## Assumptions
- User provides correct symbol format
- Testnet API keys are valid
"""
