# Pricing Strategy Analysis & Revenue Simulation

## 📌 Project Overview
This project is an end-to-end data science and business intelligence pipeline designed to analyze product pricing, calculate demand elasticity, simulate revenue impacts from different pricing strategies, and visualize the final recommendations in an interactive Tableau dashboard.

## 🎯 Business Objectives
1. **Data Engineering:** Generate and clean synthetic sales data to handle missing values, duplicates, and outliers.
2. **Exploratory Data Analysis (EDA):** Identify seasonal trends and the correlation between price and units sold.
3. **Demand Elasticity:** Calculate Price Elasticity of Demand (PED) to classify products as Elastic or Inelastic.
4. **Competitor Benchmarking:** Compare internal prices against Competitor A and Competitor B to determine market positioning.
5. **Strategy Simulation:** Model the revenue impact of three pricing strategies:
   * **Strategy A:** 10% Discount on highly elastic products.
   * **Strategy B:** 15% Discount on bundles for inelastic products.
   * **Strategy C:** 8% Premium price hike on inelastic products.
6. **Executive Dashboard:** Build a dynamic Tableau dashboard to present findings and recommendations.

## 🛠️ Technology Stack
* **Python** (Pandas, NumPy)
* **Jupyter Notebooks**
* **Tableau Public**

## 📊 Final Dashboard
![Final Dashboard](dashboard.png)

## 📂 Repository Structure
* `/datasets/` - Contains raw and processed CSV files (raw data, cleaned data, elasticity results, competitor analysis, strategy impact).
* `dataset.py` - Python script used for synthetic data generation (Data Engineering).
* `Pricing_Strategy_Analysis.ipynb` - The core Python notebook containing the end-to-end data analysis and simulation.
* `Pricing_project.twbx` - The packaged Tableau workbook containing the visualizations and dashboard.
* `README.md` - Project documentation.

## 💡 Key Findings & Recommendations
* **Demand Elasticity:** Identified distinct clusters of highly price-sensitive (elastic) products and brand-loyal (inelastic) products.
* **Competitor Positioning:** Discovered that several flagship products were significantly overpriced compared to the market average, leading to depressed sales volumes.
* **Optimal Strategy:** The simulation proved that **Strategy B (Bundle Pricing)** yields the highest net-new revenue, projecting an increase of **+$4.6M** over the baseline.

## 🚀 How to Run
1. Run the Jupyter Notebook to execute the data cleaning and simulations.
2. Open the `.twbx` file in Tableau to view the interactive dashboard.
