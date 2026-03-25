# Free Finance API Toolkit 💰

> Access stock prices, exchange rates, and economic data using free APIs. Python toolkit with no paid subscriptions needed.

## APIs Covered

| API | Key Required | Data |
|-----|-------------|------|
| [Alpha Vantage](https://www.alphavantage.co/) | ✅ Free key | Stocks, forex, crypto, fundamentals |
| [Yahoo Finance](https://finance.yahoo.com/) | ❌ No | Stock prices, historical data |
| [ExchangeRate-API](https://www.exchangerate-api.com/) | ❌ No (basic) | 150+ currency exchange rates |
| [CoinGecko](https://www.coingecko.com/en/api) | ❌ No | 10,000+ crypto prices |
| [FRED (Federal Reserve)](https://fred.stlouisfed.org/docs/api/fred/) | ✅ Free key | Economic indicators, interest rates |

## Quick Start

```bash
pip install requests
python finance.py stock AAPL
python finance.py crypto bitcoin
python finance.py forex USD EUR
```

## Stock Data (Yahoo Finance — No Key)

```python
import requests

def get_stock_price(symbol):
    """Get current stock data via Yahoo Finance"""
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{symbol}'
    headers = {'User-Agent': 'Mozilla/5.0'}
    resp = requests.get(url, headers=headers, params={'interval': '1d', 'range': '5d'})
    data = resp.json()['chart']['result'][0]
    meta = data['meta']
    
    print(f"📈 {meta['symbol']}")
    print(f"   Price: ${meta['regularMarketPrice']:.2f}")
    print(f"   Previous close: ${meta['previousClose']:.2f}")
    print(f"   Change: ${meta['regularMarketPrice'] - meta['previousClose']:.2f}")
    return meta

get_stock_price('AAPL')
get_stock_price('GOOGL')
get_stock_price('MSFT')
```

## Crypto Prices (CoinGecko — No Key)

```python
def get_crypto_prices(coins=['bitcoin', 'ethereum', 'solana']):
    """Get crypto prices via CoinGecko (free, no key)"""
    ids = ','.join(coins)
    resp = requests.get('https://api.coingecko.com/api/v3/simple/price', params={
        'ids': ids,
        'vs_currencies': 'usd',
        'include_24hr_change': 'true',
        'include_market_cap': 'true'
    })
    data = resp.json()
    
    for coin, info in data.items():
        change = info.get('usd_24h_change', 0)
        arrow = '📈' if change > 0 else '📉'
        print(f"{arrow} {coin}: ${info['usd']:,.2f} ({change:+.1f}%) | MCap: ${info.get('usd_market_cap',0):,.0f}")
    
    return data

get_crypto_prices()
```

## Exchange Rates (No Key)

```python
def get_exchange_rate(base='USD', target='EUR'):
    """Get exchange rate (free, no key)"""
    resp = requests.get(f'https://open.er-api.com/v6/latest/{base}')
    data = resp.json()
    rate = data['rates'].get(target)
    print(f"💱 1 {base} = {rate} {target}")
    print(f"   Updated: {data['time_last_update_utc']}")
    return rate

get_exchange_rate('USD', 'EUR')
get_exchange_rate('USD', 'GBP')
get_exchange_rate('BTC', 'USD')
```

## Economic Data (FRED — Free Key)

```python
FRED_KEY = 'your_free_key'  # Get at fred.stlouisfed.org

def get_economic_indicator(series_id, name=''):
    """Get economic data from Federal Reserve"""
    resp = requests.get('https://api.stlouisfed.org/fred/series/observations', params={
        'series_id': series_id,
        'api_key': FRED_KEY,
        'file_type': 'json',
        'sort_order': 'desc',
        'limit': 5
    })
    observations = resp.json().get('observations', [])
    print(f"\n{name or series_id}:")
    for obs in observations:
        print(f"  {obs['date']}: {obs['value']}")

# Key indicators
get_economic_indicator('GDP', 'US GDP')
get_economic_indicator('UNRATE', 'Unemployment Rate')
get_economic_indicator('CPIAUCSL', 'Consumer Price Index')
get_economic_indicator('FEDFUNDS', 'Federal Funds Rate')
```

## Use Cases

- **Trading bots**: Real-time price data
- **Portfolio tracking**: Monitor stock + crypto positions
- **Economic research**: Historical economic indicators
- **Currency apps**: Live exchange rates
- **Investment analysis**: Fundamental data and ratios

## Part of the Research API Suite

[View all toolkits](https://github.com/spinov001-art/awesome-free-research-apis)

## License

MIT — [Aleksej Spinov](https://github.com/spinov001-art)
