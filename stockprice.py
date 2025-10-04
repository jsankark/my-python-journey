# Get stock price
import requests
import time

API_KEY = 'd3ggla9r01qqbh56f1hgd3ggla9r01qqbh56f1i0'
BASE_URL = 'https://finnhub.io/api/v1/quote'

def fetch_stock_price(symbol):
	url = f"{BASE_URL}?symbol={symbol}&token={API_KEY}"
	response = requests.get(url)
	data = response.json()
	if 'c' in data:
		current_price = data['c']
		high_price = data['h']
		low_price = data['l']
		open_price = data['o']
		prev_close = data['pc']
		return {

			'current': current_price,
			'high': high_price,
			'low': low_price,
			'open': open_price,
			'prev_close': prev_close
		}
	else:
		return None

def main():
	symbol = input("Enter stock ticker symbol (e.g., AAPL, TSLA): ").upper()
	print(f"Monitoring {symbol} stock price. Press Ctrl+C to stop.")

	try:
		while True:
			stock_data = fetch_stock_price(symbol)
			if stock_data:
				print(	f"Current price: ${stock_data['current']:.2f} | "
						f"Open: ${stock_data['open']:.2f} | "
						f"High: ${stock_data['high']:.2f} | "
						f"Low: ${stock_data['low']:.2f} | "
						f"Prev Close: ${stock_data['prev_close']:.2f} | ")
			else:
				print("Failed to fetch data. Check your symbol or API Key.")
			time.sleep(5)
	except KeyboardInterrupt:
		print("\nStopped Monitoring.")

if __name__ == '__main__':
	main()


		

