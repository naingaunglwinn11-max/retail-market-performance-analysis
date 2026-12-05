# MARKET IQ verification

## Historical academic data

Independent Python reconciliation of the authorized coursework data passed 12 aggregate checks. The historical records contain 269,720 sales lines, 833,489 units sold and 8,289 units returned. Gross revenue was $1,764,546.44 and weighted gross margin rounded to 59.67%. The [growth case study](recorded-growth.md) explains how the revenue increase splits between comparable stores and additional recorded coverage.

The original 12 aggregate checks can be rerun with authorized coursework inputs and their baseline:

```sh
python3 verify_totals.py /path/to/authorized/Data /path/to/VALIDATION_BASELINE.json
```

## Academic V3.9 implementation

The V3.9 verification record for the Executive Overview and Growth refinements recorded 51 of 51 independent source reconciliations passing. Static inspection counted 12 report pages, nine relationships, 365 measures and 27 bookmarks across the academic project. The native Power BI checks were pending. The [design gallery](dashboard-gallery.md) shows the V3.4 design PDF that preceded those refinements.

## Public Power BI sample

The public five-page PBIP comes with deterministic fictional CSVs. Run the following from the repository root with Python 3:

```sh
python3 verify_project.py
python3 verify_totals.py power-bi/Data SyntheticBaseline.json
```

The first command passed static checks for the PBIP pointers, five report pages and nine fixture relationships. The second passed all 12 checks in [SyntheticBaseline.json](../SyntheticBaseline.json), including these results:

| Public sample measure | Verified result |
| --- | ---: |
| Sales lines | 288 |
| Units sold | 1,016 |
| Gross revenue | $8,638.00 |
| Gross profit | $2,032.00 |
| Gross margin | 23.52% |
| Returned units | 72 |

Power BI Desktop rendering and refresh, DAX execution and report interactions remain unverified on Windows. See the [sample setup](../README.md#run-the-power-bi-sample) and [model and measure guide](model-and-measures.md).
