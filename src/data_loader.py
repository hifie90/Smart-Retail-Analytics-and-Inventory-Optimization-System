import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]


def load_sales_data(filepath: str = None) -> pd.DataFrame:
    """Load the sales dataset from Excel."""
    if filepath is None:
        filepath = BASE_DIR / 'Datasets' / 'Sample - Superstore.xlsx'
    return pd.read_excel(filepath, sheet_name='Sample - Superstore', engine='openpyxl')


def load_product_data(filepath: str = None) -> pd.DataFrame:
    """Load the product dataset from Excel."""
    if filepath is None:
        filepath = BASE_DIR / 'Datasets' / 'product.xlsx'
    return pd.read_excel(filepath, sheet_name='Sheet1', engine='openpyxl')


def preview_data(df: pd.DataFrame, rows: int = 5) -> None:
    """Print basic preview information for a DataFrame."""
    print('shape:', df.shape)
    print('columns:', list(df.columns))
    print('\nhead:')
    print(df.head(rows).to_string(index=False))
    print('\ntail:')
    print(df.tail(rows).to_string(index=False))
    print('\nmissing values:')
    print(df.isna().sum())
