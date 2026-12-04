# Retail Market Performance Analysis

MATRIX College Business Intelligence and Data Analyst capstone. This Power BI project analyzes 1997–1998 sales and returns across the USA, Canada and Mexico. Its five report pages cover executive, product, customer, store and returns, and validation workflows.

[Read the historical growth case study and view the dashboard design](docs/recorded-growth.md).

## Model

Power Query prepares CSV inputs for the sales and returns fact tables. The semantic model connects them to calendar, product and store dimensions. Sales additionally connect to customers, and stores connect to regions. The model has nine declared relationships, including an inactive stock-date relationship. DAX measures cover revenue, cost, gross profit, margin, return rate, customer activity and period comparisons.

Read the [model and measure guide](docs/model-and-measures.md) for direct links to the Power Query definitions, calculated columns, DAX, relationships, and the original presentation walkthrough.

## Independent verification

All 12 local aggregate baseline checks passed using [verify_totals.py](verify_totals.py). The source data reconciled to 269,720 transaction lines, 833,489 units sold and 8,289 units returned. Gross revenue was 1,764,546.44 and gross margin was approximately 59.67%. The source for this reconciliation is the assignment CSV collection.

```sh
python3 verify_totals.py /path/to/authorized/Data /path/to/VALIDATION_BASELINE.json
```

The PBIP page definitions, model relationships and DAX were inspected statically. Interactive report rendering and DAX execution require Power BI Desktop on Windows. This case study and verification script omit the original model cache, contact-like customer records and course-supplied data.

## Sanitized Power BI Desktop project

The [PBIP entry point](power-bi/Market%20Performance%20Analysis.pbip) references the original five-page report definition and its TMDL semantic model. The public edition preserves the measure definitions, relationships, Power Query transformations and report visuals. The bundled inputs are deterministically generated fictional records. Report text referring to fixed results or the original store count has been generalized. Two validation measures reference fictional brands in the public edition.

![Diagram of the Retail semantic model](docs/architecture.png)

### Preview and verification

![Python chart of synthetic retail figures](docs/synthetic-preview.png)

The chart above is generated in Python from the bundled fixtures. The original [executive](docs/layout-previews/executive_summary.png), [product](docs/layout-previews/product_analysis.png), [customer](docs/layout-previews/customer_analysis.png) and [store and returns](docs/layout-previews/store_returns_analysis.png) previews show the coursework page layouts without customer rows or calculated values. The fifth page has a [Validation Check layout preview](docs/layout-previews/validation_check.png) drawn from the published PBIR layout and field names. All five previews show layout evidence. Power BI Desktop rendering and refresh remain unverified.

| Run | Transaction rows | Gross sales | Gross margin |
| --- | ---: | ---: | ---: |
| Original academic dataset, previously reconciled in Python | 269,720 | 1,764,546.44 | 59.67% |
| Public synthetic dataset, reconciled in Python | 288 | 8,638.00 | 23.52% |

### Reproduce

1. On Windows, open the PBIP in Power BI Desktop. In **Transform data > Manage Parameters**, set `DataFolder` to the absolute path of this repository’s `power-bi/Data` folder.
2. Apply the parameter change and refresh. The project contains no cache, so visuals need a successful local refresh to populate.
3. Run `python3 verify_project.py` to check the PBIP pointers, report page files and fixture relationships. Run `python3 verify_totals.py power-bi/Data SyntheticBaseline.json` to reconcile all 12 synthetic KPI checks. `python3 generate_demo.py` recreates the inputs.

The sanitized PBIP has been checked statically and the synthetic CSV metrics have been verified independently. **Opening and refreshing this edition in Power BI Desktop remain unverified.** The older original-data verification command remains available for an authorized local copy. [Microsoft Power BI projects documentation](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)
