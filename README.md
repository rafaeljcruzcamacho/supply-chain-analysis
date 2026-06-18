# Supply Chain Delay Analysis

**Author:** Rafael Cruz-Camacho  
**Tools:** Python (pandas), Tableau Public  
**Status:** In Progress

## Objective
Analyze a real-world supply chain dataset to identify the root causes of shipment delays.
Deliver a Tableau dashboard and a written summary of findings.

## Questions We're Answering
1. What percentage of shipments are delayed?
2. Which shipping carriers/modes have the highest delay rates?
3. Do certain product categories delay more than others?
4. Is there a relationship between order volume and delay rate?
5. What are the top 3 actionable recommendations?

## Project Structure
```
supply-chain-analysis/
├── data/
│   ├── raw/          # Original downloaded dataset (do not edit)
│   └── clean/        # Cleaned CSV exported for Tableau
├── notebooks/
│   └── analysis.py   # Main Python analysis script
├── tableau/          # Screenshots of the dashboard
├── reports/
│   └── findings.md   # Written summary of findings
└── README.md
```

## How to Run
```bash
cd supply-chain-analysis
python notebooks/analysis.py
```
Output: `data/clean/supply_chain_clean.csv` — import this into Tableau Public.

## Dataset
Source: Kaggle — DataCoSupplyChain dataset  
Link: https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis
