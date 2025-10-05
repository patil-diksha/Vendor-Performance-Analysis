# Vendor Performance Analysis - Setup Guide

## 🚀 Quick Start

This guide will help you set up and run the Vendor Performance Analysis without any errors.

## 📋 Prerequisites

### 1. Python Environment
Make sure you have Python 3.7+ installed with the following packages:

```bash
pip install pandas numpy matplotlib seaborn scipy sqlalchemy
```

### 2. Project Structure
Your project should have this structure:
```
Vendor-Performance-Analysis-/
├── data/
│   ├── purchases.csv
│   ├── sales.csv
│   ├── vendor_invoice.csv
│   └── purchase_prices.csv
├── logs/
├── inventory.db
├── ingestion_db.py
├── get_vendor_summary.py
├── Vendor Performance Analysis.ipynb
├── Exploratory Data Analysis.ipynb
└── requirements.txt
```

## 🔧 Setup Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Up Database
Run the data ingestion script to load CSV files into the database:
```bash
python ingestion_db.py
```

### Step 3: Generate Vendor Summary
Create the vendor summary table:
```bash
python get_vendor_summary.py
```

### Step 4: Run the Analysis
Open the Jupyter notebook and run cells sequentially:
```bash
jupyter notebook "Vendor Performance Analysis.ipynb"
```

## 🐛 Common Errors & Solutions

### Error: `sqlite3.OperationalError: no such table: vendor_sales_summary`
**Solution**: Run Step 3 (`python get_vendor_summary.py`) to create the table.

### Error: `ModuleNotFoundError: No module named 'seaborn'`
**Solution**: Install dependencies with `pip install -r requirements.txt`

### Error: `FileNotFoundError: [Errno 2] No such file or directory: 'inventory.db'`
**Solution**: Run Step 2 (`python ingestion_db.py`) to create the database.

### Error: Notebook shows plain text instead of cells
**Solution**: The notebook has been fixed! The original file was not in proper JSON format.

## 📊 What the Analysis Includes

### Vendor Performance Analysis Notebook
The main notebook provides comprehensive vendor performance analysis including:

1. **Data Loading & Exploration**
   - Database connection
   - Summary statistics
   - Distribution plots

2. **Data Filtering**
   - Removes negative values and inconsistencies
   - Focuses on profitable transactions

3. **Performance Analysis**
   - Top vendors by sales
   - Brand performance metrics
   - Profit margin analysis

4. **Advanced Analytics**
   - Bulk purchasing impact
   - Inventory turnover analysis
   - Statistical hypothesis testing
   - Confidence intervals

5. **Visualizations**
   - Bar charts for top performers
   - Correlation heatmaps
   - Scatter plots for strategic insights
   - Pareto charts for vendor contribution

### Exploratory Data Analysis Notebook
The EDA notebook provides foundational data understanding:

1. **Database Structure Analysis**
   - Table exploration and relationships
   - Data quality assessment
   - Sample vendor analysis

2. **Data Integration**
   - Complex SQL queries with joins
   - Aggregated summary tables creation
   - Feature engineering for business metrics

3. **Data Cleaning & Preparation**
   - Missing value handling
   - Data type corrections
   - Categorical variable cleaning

4. **Initial Visualizations**
   - Top vendor performance charts
   - Profit margin distribution
   - Correlation analysis

5. **Database Optimization**
   - Creates aggregated `vendor_sales_summary` table
   - Optimizes for future analysis performance

## 📈 Expanded Database Features

### Database Scale
- **50 Vendors** (expanded from ~5)
- **100 Brands** across 10 product categories
- **2,506 Purchase transactions**
- **2,506 Sales transactions**
- **2,441 Invoice records**
- **2 years of data** (2022-2024)
- **Total: 10,055 records** (expanded from 85)

### Product Categories
- Beverages (Coca-Cola, Pepsi, Sprite, etc.)
- Snacks (Lays, Doritos, Cheetos, etc.)
- Condiments (Heinz, Kraft, Hellmanns, etc.)
- Dairy (Dannon, Yoplait, Chobani, etc.)
- Frozen Foods (Ben & Jerrys, Häagen-Dazs, etc.)
- Breakfast Foods (Kelloggs, General Mills, etc.)
- Sports Drinks (Gatorade, Powerade, etc.)
- Coffee (Starbucks, Dunkin, Folgers, etc.)
- Pasta & Sauce (Barilla, Ragu, Prego, etc.)
- Cleaning Supplies (Clorox, Lysol, Windex, etc.)

### Data Quality Features
- Realistic price ranges and profit margins
- Seasonal variations in purchasing patterns
- Proper freight cost calculations
- Excise tax modeling
- Inventory turnover patterns
- Vendor performance diversity

## 🎯 Key Insights You'll Get

- **Top Performing Vendors**: Identify your best suppliers
- **Inventory Issues**: Find slow-moving products
- **Pricing Opportunities**: Discover bulk purchasing benefits
- **Capital Efficiency**: See where money is tied up in inventory
- **Statistical Validation**: Data-driven insights with confidence intervals

## 📁 Output Files

After running the analysis, you'll get:

1. `vendor_sales_summary.csv` - Raw data export
2. Various charts and visualizations
3. Statistical analysis results
4. Actionable insights for vendor management

## 🔍 Verification Steps

To verify everything is working:

1. Check database tables:
   ```python
   import sqlite3
   conn = sqlite3.connect('inventory.db')
   cursor = conn.cursor()
   cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
   print("Tables:", [row[0] for row in cursor.fetchall()])
   conn.close()
   ```

2. Test data loading:
   ```python
   import sqlite3
   import pandas as pd
   conn = sqlite3.connect('inventory.db')
   df = pd.read_sql_query("SELECT * FROM vendor_sales_summary", conn)
   print(f"Data shape: {df.shape}")
   conn.close()
   ```

## 🚨 Troubleshooting

If you still encounter issues:

1. **Clear Python cache**: Restart your Python kernel
2. **Check file paths**: Ensure all CSV files are in the `data/` directory
3. **Verify permissions**: Make sure you have write access for the database
4. **Update packages**: Run `pip install --upgrade pandas matplotlib seaborn scipy sqlalchemy`

## 📞 Support

If issues persist:
1. Check the log files in the `logs/` directory
2. Verify all steps were completed in order
3. Ensure you're using the correct notebook file (the fixed JSON format)

## ✅ Success Checklist

- [ ] Dependencies installed
- [ ] Database created (`inventory.db` exists)
- [ ] Data ingested (tables created)
- [ ] Vendor summary generated
- [ ] Notebook opens correctly with cells
- [ ] First cell runs without errors
- [ ] Visualizations display properly

---

**🎉 Once you complete these steps, your Vendor Performance Analysis should run without any errors!**
