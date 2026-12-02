# Retail capstone presentation excerpts

Selected text from the original capstone presentation notes. The coursework described four presentation pages. The separate Validation Check page is present in the archived and published PBIP. References to assignment inputs and results below concern the original coursework. The public PBIP uses fictional inputs.

## What I built

1. I imported and cleaned all seven assignment datasets in Power Query. The two yearly transaction files are combined into `Transaction_Data` from a folder connection.
2. I created a star/snowflake model with `Transaction_Data` and `Return_Data` as fact tables; `Customers`, `Products`, `Stores`, `Regions`, and `Calendar` are dimensions.
3. I used one-to-many, single-direction relationships. Transaction Date is the active calendar relationship; Stock Date is inactive. Stores connects to Regions.
4. I added the instructor-required Power Query columns, five DAX calculated columns, and 15 required DAX measures in `_Measures`.
5. I built four presentation pages: Executive Summary, Customer Analysis, Product Analysis, and Store and Returns.

## Demonstration order

1. Open **Transform data** and briefly show the seven cleaned queries and the folder-based transaction query.
2. Open **Model view** and explain the fact tables, dimensions, relationship direction, active/inactive date relationships, and Regions-to-Stores snowflake.
3. Open **Data or Model view** and show `_Measures`, the required measures, and the calculated columns.
4. Present the four report pages, beginning with Executive Summary and then explaining customers, products, stores, and returns.
5. Close with the recommendations and state that all numbers come from the supplied assignment CSV files.

## Recommendations

1. Protect availability and visibility for high-sales, high-margin brands.
2. Review high-return products and stores for quality, handling, or assortment issues.
3. Use sales per square foot when comparing stores of different sizes.
4. Target customer segments using both total sales and sales per customer.
5. Refresh the report regularly and keep KPI definitions consistent.
