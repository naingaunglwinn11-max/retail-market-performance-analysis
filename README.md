# MARKET IQ · Retail Market Performance Analysis

A Power BI capstone for MATRIX College that analyzes 1997–1998 retail sales, profitability, customers and returns across the USA, Canada and Mexico. I used Power Query to prepare the data and DAX to build the financial and operational measures. The analysis asks how much of the recorded sales increase came from the same stores trading in both years.

[Dashboard gallery](docs/dashboard-gallery.md) · [Growth case study](docs/recorded-growth.md) · [Verification](docs/verification.md) · [Open the sample project](#run-the-power-bi-sample)

[![MARKET IQ Executive Overview with revenue, profitability, market contribution and operating-scale KPIs](docs/market-iq-overview-design.png)](docs/market-iq-overview-design.png)

*Executive Overview from the V3.4 design preview shared in the portfolio. Select the image to see it full size.*

## What drove recorded growth?

Recorded revenue rose from **$565.24K to $1.20M**, an increase of **112.18%**. Revenue across the 13 stores with sales in both years grew **+8.40%**. Eleven additional stores appeared in the 1998 sales ledger and accounted for **92.51%** of the increase. Their opening dates all precede 1997, so the change reflects additional recorded coverage. [Read the growth breakdown and market contributions](docs/recorded-growth.md).

[![MARKET IQ Growth and Market Intelligence with the revenue growth bridge and recorded store coverage](docs/market-iq-previews/growth-market-intelligence.png)](docs/market-iq-previews/growth-market-intelligence.png)

*Growth & Market Intelligence from the V3.4 design preview. The [full gallery](docs/dashboard-gallery.md) includes Product, Customer, Stores and Returns, Assurance, detail pages and tooltip examples.*

## Verification

| Evidence | Result |
| --- | --- |
| Historical academic data | 12 aggregate checks reconciled 269,720 sales lines, $1.76M in revenue and 59.67% weighted gross margin. |
| V3.9 academic implementation | Project evidence records 51 of 51 source reconciliations passing. Static checks covered 12 pages and nine model relationships. |
| Public Power BI sample | Re-ran both repository checks. All 12 synthetic KPI checks passed, as did static checks for five report pages and nine fixture relationships. |

The gallery shows the V3.4 design. The later academic implementation and the public sample have separate verification records. Power BI Desktop rendering, refresh and native DAX execution remain unverified. [See the verification scope and commands](docs/verification.md).

## Run the Power BI sample

The repository includes a five-page Power BI project with a semantic model, DAX measures and fictional CSV inputs. Its report pages cover executive performance, products, customers, stores and returns, and validation. See the [sample chart](docs/synthetic-preview.png) and [model and measure guide](docs/model-and-measures.md).

1. Download or clone the repository. On Windows, open [Market Performance Analysis.pbip](power-bi/Market%20Performance%20Analysis.pbip) in Power BI Desktop.
2. In **Transform data > Manage Parameters**, set `DataFolder` to the absolute path of this repository’s `power-bi/Data` folder.
3. Apply the parameter change and refresh to populate the report from the included CSVs.

[Original capstone presentation excerpts](docs/capstone-presentation-excerpts.md) · [Semantic model diagram](docs/architecture.png)
