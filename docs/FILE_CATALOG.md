# File catalog

The file names have been corrected and organized by tool. The original workbook/report binaries remain identical to their earlier Git blobs. The [manifest](original-files.json) records both names, byte sizes and original Git blob hashes.

## Excel

| Workbook | Observed contents |
|---|---|
| [Student data cleaning](../excel/01-student-data-cleaning.xlsx) | 5 sheets; preparation of names, subjects and marks; no chart parts |
| [Sales table preparation](../excel/02-sales-table-preparation.xlsx) | 4 sheets (one blank in the saved workbook); sales-ID, employee, region and sales columns; no chart parts |
| [City sales and orders](../excel/03-city-sales-orders.xlsx) | 1 sheet, 19 city records; no chart parts |
| [Monthly sales and profit](../excel/06-monthly-sales-profit.xlsx) | 2 sheets (one blank); 12 months, 5 chart parts |
| [Sales, project and target analysis](../excel/07-sales-project-and-target-analysis.xlsx) | 4 sheets; 28 product-region rows, 8 tasks and 4 target metrics. 5 chart parts (including combined chart components) and 1 pivot table |
| [Regression and what-if analysis](../excel/08-regression-what-if-analysis.xlsx) | 7 sheets; 55 unique order IDs in the main source sheet, 3 chart parts and 1 pivot table |

Chart-part counts describe the ZIP package, not necessarily independent visual objects rendered by Excel. No external workbook link parts were found. Formula recalculation and formatting were not tested in Excel. Some sheets include repeated or summary/auxiliary records; they should not be indiscriminately combined.

## Power BI

| Report | Observed saved definition |
|---|---|
| [Report setup](../power-bi/04-report-setup.pbix) | One page named Page 1, DataModel part present, no stored visual definitions found. Treat as a draft rather than a finished dashboard. |
| [Report visualizations](../power-bi/05-report-visualizations.pbix) | One page named Page 1, DataModel part present, 8 visual definitions: 3 cards (sales, profit, quantity), region sales column chart, product sales bar chart, category profit donut, quarterly sales line chart and category/region slicer. |

These descriptions come from the report package metadata. The data model, measure results, native render and filter behavior were not executed. The Power BI report's source data is not assumed to be equivalent to any Excel workbook.

## Tableau

- [Original](../tableau/09-10-sales-regression-original.twb): eight worksheets named Sheet 1–Sheet 8, one dashboard named Dashboard 1. Saved source is an external Excel file not included under its original name.
- The original workbook is unchanged. Use the documented manual reconnection procedure; no modified TWB is published.

The workbook in [Excel practical 08](../excel/08-regression-what-if-analysis.xlsx) contains a sheet with the expected name and all 11 expected source columns. It is a candidate replacement, not a verified copy of the original external file. Follow the [reconnection guide](REPRODUCIBILITY.md#tableau-source-reconnection).

## Data responsibility

The coursework's original publisher, dataset generation methods, licenses and consent for redistribution are unknown. Some educational records include names. The preview-generation code avoids plotting or exporting individual names or order IDs. The original files may still contain such fields; check them before sharing beyond the existing repository.
