"""
Phase 1: Data Collection & Loading
Generates a realistic synthetic pricing dataset with 1,000 rows.
Introduces realistic noise (nulls, duplicates, outliers) and saves to CSV.
"""

import pandas as pd
import numpy as np
from datetime import datetime

def generate_synthetic_data(num_rows=1000, seed=42):
    np.random.seed(seed)
    
    # Base data
    product_ids = [f'P{str(i).zfill(3)}' for i in range(1, 21)]
    product_names = [
        "Laptop Stand", "Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", 
        "Monitor Arm", "Webcam 1080p", "Bluetooth Headphones", "Ergonomic Chair", 
        "Desk Mat", "HDMI Cable", "External SSD 1TB", "Smartphone Stand", 
        "Gaming Mouse", "Wireless Charger", "Microphone", "Portable Monitor", 
        "Tablet Holder", "Noise Cancelling Earbuds", "Ring Light", "Cable Organizer"
    ]
    categories = ["Electronics", "Accessories", "Peripherals"]
    
    # Map products to categories and base prices
    prod_meta = []
    for i, pid in enumerate(product_ids):
        cat = categories[i % len(categories)]
        base_price = np.random.uniform(15, 450)
        prod_meta.append((pid, product_names[i], cat, base_price))
        
    regions = ["North", "South", "East", "West"]
    dates = pd.date_range(start='2023-01-01', end='2023-12-01', freq='MS')
    
    data = []
    for _ in range(num_rows):
        pid, pname, cat, base_price = prod_meta[np.random.randint(0, len(prod_meta))]
        date = np.random.choice(dates)
        region = np.random.choice(regions)
        
        # our_price with some variation around base_price
        our_price = base_price * np.random.uniform(0.9, 1.1)
        
        # competitors
        competitor_a_price = our_price * np.random.uniform(0.85, 1.15)
        competitor_b_price = our_price * np.random.uniform(0.80, 1.20)
        
        # cost price
        cost_price = our_price * np.random.uniform(0.60, 0.75)
        
        # discount
        discount_pct = np.random.choice([0, 5, 10, 15, 20, 25, 30], p=[0.4, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1])
        
        # units sold (inversely correlated with price + seasonality)
        # Seasonality (peak in Nov/Dec)
        month = pd.to_datetime(date).month
        seasonality = 1.5 if month in [11, 12] else 1.0
        
        # Base demand varies by price level (lower price -> higher volume)
        base_demand = max(10, 5000 / our_price)
        units_sold = int(base_demand * seasonality * np.random.uniform(0.8, 1.2))
        if units_sold < 0: units_sold = 0
        
        data.append([
            pid, pname, cat, date, round(our_price, 2), 
            round(competitor_a_price, 2), round(competitor_b_price, 2),
            units_sold, round(cost_price, 2), discount_pct, region
        ])
        
    columns = [
        "product_id", "product_name", "category", "date", "our_price", 
        "competitor_a_price", "competitor_b_price", "units_sold", 
        "cost_price", "discount_pct", "region"
    ]
    df = pd.DataFrame(data, columns=columns)
    
    # Introduce Noise
    # 3% null values randomly scattered in numerical columns
    num_nulls = int(num_rows * 11 * 0.03) # 3% of total cells roughly, let's just pick 3% of rows to have a null
    for _ in range(int(num_rows * 0.03)):
        col = np.random.choice(["our_price", "competitor_a_price", "units_sold", "cost_price"])
        row = np.random.randint(0, num_rows)
        df.loc[row, col] = np.nan
        
    # 1% price outliers
    for _ in range(int(num_rows * 0.01)):
        row = np.random.randint(0, num_rows)
        df.loc[row, "our_price"] = df.loc[row, "our_price"] * np.random.choice([0.1, 10.0]) # either 10x or 0.1x
        
    # 2% duplicate rows
    duplicates = df.sample(int(num_rows * 0.02), replace=True)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    return df

def main():
    print("--- Phase 1: Data Collection & Loading ---")
    df = generate_synthetic_data(num_rows=1000, seed=42)
    
    output_path = "pricing_data.csv"
    df.to_csv(output_path, index=False)
    print(f"Dataset successfully saved to {output_path}\n")
    
    # Load it back and print summary
    df_loaded = pd.read_csv(output_path)
    
    print("Shape:", df_loaded.shape)
    print("\nData Types:")
    print(df_loaded.dtypes)
    print("\nFirst 5 Rows:")
    print(df_loaded.head())
    print("\nNull Count per Column:")
    print(df_loaded.isnull().sum())

if __name__ == "__main__":
    main()
