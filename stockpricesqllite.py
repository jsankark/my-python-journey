import requests
import time
import sqlite3
from datetime import datetime

API_KEY = 'd3ggla9r01qqbh56f1hgd3ggla9r01qqbh56f1i0'
BASE_URL = 'https://finnhub.io/api/v1/quote'
DB_NAME = 'stock_data.db'

# Table Creation
def create_table():
	conn = sqlite3.connect(DB_NAME)
	c = conn.cursor()
	c.execute('''
		CREATE TABLE IF NOT EXISTS stock_prices (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			symbol TEXT NOT NULL,
			price REAL NOT NULL,
			timestamp TEXT NOT NULL
			)
		''')
	conn.commit()
	conn.close()

def save_price(symbol, price):
	conn = sqlite3.connect(DB_NAME)
	c = conn.cursor()
	timestamp = datetime.now().isoformat()
	c.execute('INSERT INTO stock_prices (symbol,price,timestamp) VALUES (?,?,?)', (symbol,price,timestamp))
	conn.commit()
	conn.close()

def fetch_stock_price(symbol):
	url = f"{BASE_URL}?symbol={symbol}&token={API_KEY}"
	response = requests.get(url)
	data = response.json()
	if 'c' in data:
		# current_price = data['c']
		# high_price = data['h']
		# low_price = data['l']
		# open_price = data['o']
		# prev_close = data['pc']
		# return {

		# 	'current': current_price,
		# 	'high': high_price,
		# 	'low': low_price,
		# 	'open': open_price,
		# 	'prev_close': prev_close
		# }
		return data['c']
	else:
		return None	

def query_prices(symbol,start_date,end_date):
	conn = sqlite3.connect(DB_NAME)
	c = conn.cursor()
	c.execute('''
		SELECT timestamp, price FROM stock_prices
		WHERE symbol = ? AND timestamp BETWEEN ? AND ?
		ORDER BY timestamp ASC
		''', (symbol,start_date,end_date))
	rows = c.fetchall()
	conn.close()
	return rows

def main():
	symbol = input("Enter stock ticker symbol (e.g., AAPL, TSLA): ").upper()
	create_table()
	print(f"Monitoring {symbol} stock price. Press Ctrl+C to stop.")

	# Option to query historical data
	query = input("Do you want to query historical data? (y/n): ").lower()
	if query == 'y':
		start_date = input("Enter start date (YYYY-MM-DDTHH:MM:SS): ")
		end_date = input("Enter end date (YYYY-MM-DDTHH:MM:SS): ")
		data = query_prices(symbol,start_date,end_date)
		if data:
			for timestamp, price in data:
				print(f"{timestamp}: ${price:.2f}")
		else:
			print("No data found for the given range.")
		return


	try:
		while True:
			price = fetch_stock_price(symbol)
			if price:
				print(f"Current price of {symbol}: ${price:.2f}")
				save_price(symbol,price)
			else:
				print("Failed to fetch data. Check your symbol or API Key.")
			time.sleep(5)
	except KeyboardInterrupt:
		print("\nStopped Monitoring.")

if __name__ == '__main__':
	main()