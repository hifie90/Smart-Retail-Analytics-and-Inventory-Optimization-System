# Smart Retail Analytics and Inventory Optimization System

This repository contains the starter files for a final year project on retail analytics and inventory optimization for Nepali eCommerce businesses.

## Project goal
- Load and explore sales and product datasets
- Build analytics for sales trends, inventory, and performance
- Develop demand forecasting and reorder recommendations
- Create a dashboard or notebook-based report

## Files created
- `requirements.txt` — Python dependencies
- `notebooks/01_data_exploration.ipynb` — starter notebook for data exploration
- `src/data_loader.py` — helper functions to load datasets

## How to start
1. Create a Python environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run the terminal helper script:
   ```bash
   python src/run_data_exploration.py
   ```
3. Open and run `notebooks/01_data_exploration.ipynb`.
4. Use the notebook to explore the data and add analysis cells.

## Dataset location
- `Datasets/Sample - Superstore.xlsx`
- `Datasets/product.xlsx`

## Next recommended steps
1. Explore missing values and date formats
2. Analyze sales by category, region, and product
3. Build a demand forecasting model
4. Add inventory reorder logic based on forecasted demand
