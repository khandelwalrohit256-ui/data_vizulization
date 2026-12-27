# Data Visualization & Business Intelligence

A learning portfolio of Excel, Power BI and Tableau coursework, covering data preparation, charts, pivot summaries, dashboards, sales analysis and introductory correlation/regression.

**6 Excel workbooks · 2 Power BI reports · 1 original Tableau workbook**

The original coursework files are preserved byte-for-byte. The portfolio documentation, reproducibility checks, static previews and Tableau reconnection guide are AI-assisted improvements.

## Featured analyses

### Monthly sales and profitability — Excel

[Workbook](excel/06-monthly-sales-profit.xlsx) · [Preview](previews/monthly-sales.png)

Twelve monthly records contain INR 728,000 in sales, INR 478,000 in expenses and INR 250,000 in profit. The recorded overall profit margin is 34.3%, and December has the highest sales (INR 82,000). Each month's profit reconciles to sales minus expenses.

![Monthly sales and expense trends and monthly profit bars](previews/monthly-sales.png)

### Sales breakdown and target achievement — Excel

[Workbook](excel/07-sales-project-and-target-analysis.xlsx) · [Preview](previews/sales-breakdown.png)

The 28 product-region records sum to 2,376,200 in source units. Electronics contributes the largest category total (1,209,500); the South region has the highest recorded sales (645,100). Separate sheets contain an eight-task Gantt chart and four target/actual metrics.

![Category and region breakdowns, cumulative product sales, and target achievement](previews/sales-breakdown.png)

### Order-level sales and regression — Excel and Tableau

[Excel workbook](excel/08-regression-what-if-analysis.xlsx) · [Tableau original](tableau/09-10-sales-regression-original.twb) · [Reconnection guide](docs/REPRODUCIBILITY.md#tableau-source-reconnection)

There are 55 unique order IDs in the regression sheet. Total recorded sales are 33,853,900 in source units. Advertising spend and sales have a Pearson correlation of approximately 0.950 in these records; this is a descriptive association, not proof of causation or forecast accuracy.

![Scatter plot of advertising spend and sales with sales by category](previews/regression-sales.png)

All three images are reproducible, AI-assisted static previews generated from the saved workbook data; **they are not native Excel, Power BI or Tableau screenshots**. The datasets above are separate exercises and their totals should not be combined.

## Excel, Power BI and Tableau practice

| File | Focus |
|---|---|
| [01 — Student data cleaning](excel/01-student-data-cleaning.xlsx) | TRIM, PROPER and preparation of student-record examples |
| [02 — Sales table preparation](excel/02-sales-table-preparation.xlsx) | Employee-region sales table |
| [03 — City sales and orders](excel/03-city-sales-orders.xlsx) | City/state sales and order records |
| [04 — Power BI report setup](power-bi/04-report-setup.pbix) | Early report/model draft; no stored visuals found |
| [05 — Power BI report visualizations](power-bi/05-report-visualizations.pbix) | Sales, profit and quantity cards; region/product/category charts, quarterly sales and slicer |
| [06 — Monthly sales and profit](excel/06-monthly-sales-profit.xlsx) | Twelve-month financial practice, chart exercises |
| [07 — Sales, project and target analysis](excel/07-sales-project-and-target-analysis.xlsx) | Pivot/chart, product concentration, Gantt chart and target metrics |
| [08 — Regression and what-if analysis](excel/08-regression-what-if-analysis.xlsx) | Order records, pivot summaries, what-if tables, correlation and regression |
| [09–10 — Tableau sales regression](tableau/09-10-sales-regression-original.twb) | Eight worksheets and one dashboard; source reconnection required |

See the [file catalog](docs/FILE_CATALOG.md) for the verified structural inventory and the [reproducibility guide](docs/REPRODUCIBILITY.md) for opening the native files and limitations.

## How to explore

1. Clone the repository or download the specific native file.
2. Open the Excel workbook in Microsoft Excel, the PBIX file in Power BI Desktop, or the TWB workbook in Tableau Desktop.
3. For Tableau, use the [reconnection guide](docs/REPRODUCIBILITY.md#tableau-source-reconnection). The original external source is unavailable; a compatible-looking Excel sheet is available, but native refresh remains unverified.
4. Use the PNG previews for a quick GitHub review without the desktop applications.

Optional Python checks and regeneration (Python 3.12):

```bash
python scripts/verify_repository.py
python -m pip install -r requirements.txt
python scripts/build_previews.py
```

## Repository layout

```text
excel/       Original Excel workbooks
power-bi/    Original Power BI reports
tableau/     Original Tableau workbook
previews/    Static data-derived PNGs
docs/        Catalog, original-file hashes, and reproduction notes
scripts/     Verification and preview generation
```

## Verification and limitations

- Nine original native files are preserved without rewriting their formulas, charts, data models or formatting.
- Workbook containers, available report metadata, Tableau XML and the original Git blob hashes were checked.
- Three previews (eight chart panels) were regenerated from the source workbooks and visually reviewed.
- Native Excel recalculation, Power BI interactivity/refresh and Tableau refresh/rendering are still untested.
- Source data attribution and reuse permissions are not established; use these materials for learning and verify the privacy and provenance of the original records before redistribution.

[Maintainer's GitHub profile](https://github.com/khandelwalrohit256-ui) · Learning data analysis, visualization and AI/ML.
