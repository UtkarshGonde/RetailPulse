import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed/books_catalog_cleaned.csv")

def test_dataset_exists():
    assert DATA_PATH.exists()

def test_no_missing_values():
    df = pd.read_csv(DATA_PATH)
    assert df.isnull().sum().sum() == 0

def test_no_duplicate_urls():
    df = pd.read_csv(DATA_PATH)
    assert df['product_url'].is_unique
    
def test_price_are_positive():
    df = pd.read_csv(DATA_PATH)
    assert (df['product_price'] > 0).all()

def test_rating_are_valid():
    df = pd.read_csv(DATA_PATH)
    assert df['rating'].between(1,5).all()

def test_stock_is_non_negative():
    df = pd.read_csv(DATA_PATH)
    assert  (df['stock_quantity'] >= 0).all()

def test_currency_is_gbp():
    df = pd.read_csv(DATA_PATH)
    assert (df['currency'] == 'GBP').all()


