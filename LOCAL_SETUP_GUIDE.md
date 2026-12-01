# Start here (Windows / PyCharm)
1. Extract and open this directory in PyCharm. Install Python 3.11 and Docker Desktop (or use an existing local MySQL 8 server).
2. In the project terminal (PowerShell):
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```
3. Edit .env with strong passwords (URL-encode special characters in DATABASE_URL). Start Docker Desktop and run `docker compose up -d`. Wait for MySQL to be healthy (`docker compose logs mysql`). For an existing server create a disposable database named retail and configure DATABASE_URL instead.
4. Download https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce via the Download button; extract CSVs into data/raw. Required: olist_customers_dataset.csv, olist_orders_dataset.csv, olist_order_items_dataset.csv, olist_order_payments_dataset.csv.
5. Set the Python process connection string to match .env:
```powershell
$env:DATABASE_URL='mysql+pymysql://retail:YOUR_PASSWORD@127.0.0.1:3306/retail'
.\.venv\Scripts\python.exe -m src.db
.\.venv\Scripts\python.exe -m src.run
.\.venv\Scripts\python.exe -m pytest -q
```
The loader replaces the four tables: use a dedicated project database only. Select .venv as PyCharm interpreter. Open docs/index.html in Chrome after execution. Inspect artifacts/results.json and CSVs. Do not publish raw or per-customer artifacts. If the analysis errors, inspect the traceback before publishing; no results are generated on failure.
