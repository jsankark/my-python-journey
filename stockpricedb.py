import sqlite3

# Connect to the SQLite database file
conn = sqlite3.connect('stock_data.db')  # Replace with your DB file name

# Create a cursor object to execute SQL queries
cursor = conn.cursor()

# Write your SQL query
query = 'SELECT * FROM stock_price;'  # Replace with your table name

# Execute the query
cursor.execute(query)

# Fetch all rows from the executed query
rows = cursor.fetchall()

# Loop through and print each row
for row in rows:
    print(row)

# Close the cursor and connection to free resources
cursor.close()
conn.close()