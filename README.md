
# RetailPulse – E-commerce Product Intelligence & Sales Analytics Platform

## Project Overview

RetailPulse is an end-to-end data automation and analytics project designed to collect, clean, validate, transform, and analyze e-commerce product data.

The project demonstrates how automated data pipelines can help businesses monitor product listings, pricing, product ratings, and inventory information.

The current implementation uses Books to Scrape as a practice data source. The planned business implementation focuses on electronics products.

## Business Objectives

- Monitor product prices and availability.
- Identify product pricing trends.
- Analyze product ratings and inventory.
- Maintain reliable and high-quality data.
- Automate recurring data processing workflows.
- Build a foundation for e-commerce business intelligence.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Web Scraping | Requests, BeautifulSoup, XPath, lxml |
| Data Processing | Pandas, NumPy |
| Database | PostgreSQL, Supabase |
| Database Integration | SQLAlchemy |
| Data Quality | Python, Pandas |
| Testing | Pytest |
| Automation | Cron |
| Version Control | Git, GitHub |

## Project Features

### 1. Web Scraping
- Extract product information from web pages.
- Support CSS selectors and XPath.
- Handle pagination and request failures.

### 2. Data Cleaning
- Convert prices into numeric values.
- Standardize product ratings.
- Handle missing and invalid values.
- Generate cleaned datasets.

### 3. Data Quality Management
- Validate product records.
- Detect duplicate product URLs.
- Identify invalid prices, ratings, and stock quantities.
- Generate timestamped JSON quality reports.
- Store historical quality results in PostgreSQL.

### 4. Database Integration
- Connect Python applications to PostgreSQL.
- Load data into staging tables.
- Perform incremental MERGE operations.
- Avoid unnecessary updates to unchanged records.

### 5. Pipeline Automation
- Execute multiple ETL stages in sequence.
- Log pipeline execution details.
- Track pipeline success and failure.
- Schedule automated execution using Cron.

### 6. Automated Testing
- Validate data quality rules using Pytest.
- Detect invalid product prices.
- Execute tests as part of the ETL pipeline.

## Project Architecture

```text
Web Source
    |
    v
Product Scraping
    |
    v
Raw Data
    |
    v
Data Cleaning
    |
    v
Data Quality Validation
    |
    v
Quality Reporting
    |
    v
PostgreSQL Staging
    |
    v
Incremental MERGE
    |
    v
PostgreSQL Products Table
```

## Project Structure

```text
retailpulse/
|
├── config/
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
|
├── logs/
├── reports/
|
├── src/
│   ├── database/
│   ├── ingestion/
│   ├── pipeline/
│   ├── quality/
│   ├── scraper/
│   └── transformation/
|
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/UtkarshGonde/RetailPulse.git
cd RetailPulse
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

Mac/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=your_postgresql_connection_string
```

Never commit your `.env` file or database credentials.

### 6. Execute automated tests

```bash
python -m pytest tests/ -v
```

### 7. Run the ETL pipeline

```bash
python -m src.pipeline.run_pipeline
```

## Data Quality Results

The practice dataset contains 1,000 product records.

| Metric | Result |
|---|---:|
| Total Records | 1,000 |
| Valid Records | 1,000 |
| Rejected Records | 0 |
| Data Quality Score | 100% |

These figures represent a successful validation run on the current practice dataset, not production electronics or sales data.

## Future Enhancements

- Integrate an authorized electronics product data source.
- Develop product price history tracking.
- Build sales analytics using transaction data.
- Design a dimensional data warehouse.
- Create interactive dashboards using Streamlit and Plotly.
- Analyze product pricing and sales performance.
- Add advanced monitoring and pipeline alerts.

## Author

**Utkarsh Gonde**

GitHub: https://github.com/UtkarshGonde
