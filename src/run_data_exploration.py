import matplotlib
matplotlib.use('Agg')
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from src.data_loader import load_sales_data, load_product_data


def main() -> None:
    base_dir = Path(__file__).resolve().parents[1]
    sales_path = base_dir / 'Datasets' / 'Sample - Superstore.xlsx'
    product_path = base_dir / 'Datasets' / 'product.xlsx'

    sales_df = load_sales_data(sales_path)
    product_df = load_product_data(product_path)

    print('Sales dataset loaded')
    print('  shape:', sales_df.shape)
    print('  columns:', sales_df.columns.tolist())
    print('Product dataset loaded')
    print('  shape:', product_df.shape)
    print('  columns:', product_df.columns.tolist())

    print('\nMissing values for sales:')
    print(sales_df.isna().sum())

    print('\nMissing values for product:')
    print(product_df.isna().sum())

    sales_df['Order Date'] = pd.to_datetime(sales_df['Order Date'], errors='coerce')
    print('\nSample order dates:')
    print(sales_df['Order Date'].head(5).to_string(index=False))


if __name__ == '__main__':
    main()
