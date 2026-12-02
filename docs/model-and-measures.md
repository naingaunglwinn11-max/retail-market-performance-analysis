# Model and measure guide

This capstone combines two years of retail sales and returns in a shared Power BI semantic model. The published copy uses fictional source rows from the checked-in CSVs. The original report had four presentation pages and a separate validation page.

## Inputs and Power Query

Each link opens the original table definition and its M partition in the sanitized project.

| Query | Grain and transformations |
| --- | --- |
| [Transaction_Data](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/Transaction_Data.tmdl) | One sales line. Loads the two named yearly CSVs, applies types, calculates inventory age, and adds a line ID. |
| [Return_Data](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/Return_Data.tmdl) | One return line by date, product and store. |
| [Products](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/Products.tmdl) | One product. Price and cost feed the revenue and cost measures. |
| [Customers](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/Customers.tmdl) | One customer. The public rows are fictional. |
| [Stores](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/Stores.tmdl) | One store. Floor area supports productivity measures. |
| [Regions](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/Regions.tmdl) | One region. Stores link to the regional hierarchy. |
| [Calendar](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/Calendar.tmdl) | One day. Its date drives time-intelligence measures. |

[DataFolder parameter](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/expressions.tmdl) · [Nine relationships](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/relationships.tmdl) · [All 67 measure definitions](../power-bi/Market%20Performance%20Analysis.SemanticModel/definition/tables/_Measures.tmdl)

## DAX interpretation

| Measure | Calculation and reading |
| --- | --- |
| Total Revenue | Sum of sales quantity multiplied by related retail price. |
| Total Cost | Sum of sales quantity multiplied by related product cost. |
| Total Profit and Profit Margin | Revenue less cost, then gross profit divided by gross revenue. |
| Return Rate | Returned units divided by sold units in the filter context. |
| Total Transactions and Total Returns | Counts rows in the sales and return facts respectively. |
| Active Customers and Sales per Customer | Distinct purchasing customer keys and gross sales divided by that count. |
| Sales per SqFt | Gross sales divided by the floor area of stores in context. |
| YTD Revenue and Last Month Revenue | Year-to-date sales and sales in the prior month based on the Calendar filter. |
| Previous Year Sales | Sales from the prior year for the matching Calendar period. |
| Demo Orchard and Demo Pantry Average Retail Price | Unweighted product-price averages filtered to the corresponding fictional brand. |

Calendar filters sales through the active transaction-date relationship. The stock-date relationship stays inactive. The independent Python baseline compares aggregate results from CSVs. A successful Desktop refresh and DAX evaluation are still pending.

## Presentation

The archived presentation walked through Power Query, the model, the measure definitions, and then the executive, customer, product, and store and returns pages. Its recommendations were to balance margin and return rate against sales when reviewing products, compare store productivity using sales per square foot, and pair total sales with sales per customer when comparing segments. Those recommendations came from the academic exercise. The bundled fictional inputs support reproduction and exploration.

Read the [selected original presentation notes](capstone-presentation-excerpts.md) for the author's walkthrough and recommendations.
