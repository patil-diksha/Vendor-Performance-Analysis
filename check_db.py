import sqlite3

# Connect to database
conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

# Get all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [row[0] for row in cursor.fetchall()]
print("Tables in database:", tables)

# Check if vendor_sales_summary exists and get row count
if 'vendor_sales_summary' in tables:
    cursor.execute("SELECT COUNT(*) FROM vendor_sales_summary")
    row_count = cursor.fetchone()[0]
    print(f"vendor_sales_summary has {row_count} rows")
    
    # Show first few rows
    cursor.execute("SELECT * FROM vendor_sales_summary LIMIT 3")
    rows = cursor.fetchall()
    print("Sample data:")
    for row in rows:
        print(row)
else:
    print("vendor_sales_summary table does not exist!")

conn.close()
