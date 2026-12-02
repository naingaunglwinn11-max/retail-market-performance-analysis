# Retail Market Performance Analysis

MATRIX College Business Intelligence and Data Analyst capstone. This Power BI project analyzes 1997–1998 sales and returns across the USA, Canada and Mexico. Its five report pages cover executive, product, customer, store and returns, and validation workflows.

## Model

Power Query prepares CSV inputs for the sales and returns fact tables. The semantic model connects them to calendar, product and store dimensions. Sales additionally connect to customers, and stores connect to regions. The model has nine declared relationships, including an inactive stock-date relationship. DAX measures cover revenue, cost, gross profit, margin, return rate, customer activity and period comparisons.

## Independent verification

All 12 local aggregate baseline checks passed using [verify_totals.py](verify_totals.py). The source data reconciled to 269,720 transaction lines, 833,489 units sold and 8,289 units returned. Gross revenue was 1,764,546.44 and gross margin was approximately 59.67%. The source for this reconciliation is the assignment CSV collection.

```sh
python3 verify_totals.py /path/to/authorized/Data /path/to/VALIDATION_BASELINE.json
```

The PBIP page definitions, model relationships and DAX were inspected statically. Interactive report rendering and DAX execution require Power BI Desktop on Windows. This case study and verification script omit the original model cache, contact-like customer records and course-supplied data.
