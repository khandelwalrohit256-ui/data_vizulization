# Reproducibility guide

## Excel

Open the linked workbook with Microsoft Excel to explore its native formulas, tables, charts and pivot features. Refresh/recalculate only on a local copy. The saved workbook values are used for the static previews; the originals were not recalculated or changed.

## Power BI

Open the PBIX reports in Power BI Desktop. If prompted to refresh or locate a source file, inspect the original data-source settings and supply the actual source. No external source has been invented. Report 04 is an early setup draft, whereas report 05 has eight stored visuals. Native rendering and refresh remain unverified.

## Tableau source reconnection

The original TWB refers to an absolute local path ending in `Regression_Model_Practical_Dataset.xlsx`, a file not present in the repository.

A [candidate workbook](../excel/08-regression-what-if-analysis.xlsx) contains `Regression_Sales_Data`, the exact worksheet name expected by Tableau, with the following 11 expected source columns:

`Order_ID`, `Date`, `Customer_Name`, `Region`, `Category`, `Product_Name`, `Units_Sold`, `Unit_Price`, `Sales`, `Advertising_Spend`, `Profit`.

The sheet contains 55 unique order IDs and two extra non-order rows in the larger sheet area. The same 55 order records are also present in Sheet1 and Sheet5 of the Excel workbook. The original external Excel file is unavailable, so exact equality with that source cannot be verified.

1. Open the [original TWB](../tableau/09-10-sales-regression-original.twb) from a local clone. Save a local copy before making changes.
2. Edit the existing Excel connection in the Data Source tab and select the candidate workbook manually.
3. Retain the `Regression_Sales_Data` sheet; inspect column types, especially dates and numeric measures.
4. Exclude auxiliary/non-order rows (for example, filter to nonempty `Order_ID` values beginning with `ORD-`).
5. Check 55 unique orders and a total Sales value of 33,853,900 for the candidate data. Review all eight worksheets and the dashboard, then save a local copy.
6. If the results do not match the original assignment, obtain and reconnect the exact original source rather than treating this candidate as equivalent.

The [original TWB](../tableau/09-10-sales-regression-original.twb) is preserved unchanged. No native Tableau refresh or dashboard rendering was possible during this review. A modified TWB was not published because the workbook contains embedded metadata that should be reviewed before redistribution.

## Static previews

The [preview generator](../scripts/build_previews.py) reads saved workbook values with openpyxl and plots aggregate data with Matplotlib. It does not save or alter the Excel files. A reader warning about unsupported sparklines may appear; because the files are read-only and never rewritten, original sparkline content is preserved.

```bash
python -m pip install -r requirements.txt
python scripts/build_previews.py
```

The generator verifies source headers, row counts, uniqueness, numeric values and the monthly profit reconciliation. The previews do not represent native screenshots and do not claim to validate workbook formulas or report measures. Currency is labeled INR only when the source column specifies it; other source units are left unspecified.

For independent practice, recreate the charts in Excel/Tableau and explain how changing a filter affects the totals. Review the association between sales and advertising without treating correlation as causality.

## Repository integrity

```bash
python scripts/verify_repository.py
```

This standard-library script verifies original-file Git blob hashes, ZIP file integrity, Tableau XML and local Markdown links. GitHub Actions also regenerates the previews in a separate temporary folder. Passing these checks does not certify native BI interactions or dataset licensing.
