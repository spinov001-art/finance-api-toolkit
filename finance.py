#!/usr/bin/env python3
"""Free Finance API Toolkit"""
import requests, argparse, json, sys

def stock(symbol):
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{symbol}'
    resp = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, params={'interval':'1d','range':'5d'})
    meta = resp.json()['chart']['result'][0]['meta']
    print(f"{meta['symbol']}: ${meta['regularMarketPrice']:.2f} (prev: ${meta['previousClose']:.2f})")

def crypto(coin):
    resp = requests.get('https://api.coingecko.com/api/v3/simple/price', params={
        'ids': coin, 'vs_currencies': 'usd', 'include_24hr_change': 'true'
    })
    data = resp.json().get(coin, {})
    print(f"{coin}: ${data.get('usd',0):,.2f} ({data.get('usd_24h_change',0):+.1f}%)")

def forex(base, target):
    resp = requests.get(f'https://open.er-api.com/v6/latest/{base}')
    rate = resp.json()['rates'].get(target, 'N/A')
    print(f"1 {base} = {rate} {target}")

def main():
    parser = argparse.ArgumentParser(description='Finance data (free APIs)')
    sub = parser.add_subparsers(dest='cmd')
    s = sub.add_parser('stock'); s.add_argument('symbol')
    c = sub.add_parser('crypto'); c.add_argument('coin')
    f = sub.add_parser('forex'); f.add_argument('base'); f.add_argument('target')
    args = parser.parse_args()
    if args.cmd == 'stock': stock(args.symbol)
    elif args.cmd == 'crypto': crypto(args.coin)
    elif args.cmd == 'forex': forex(args.base, args.target)
    else: parser.print_help()

if __name__ == '__main__':
    main()
