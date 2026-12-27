"""Recreate static, data-derived portfolio previews without editing the native workbooks.

These are independent Matplotlib illustrations, not screenshots from Excel,
Power BI or Tableau. Only aggregate data is plotted.
"""
from collections import defaultdict
from pathlib import Path
from statistics import correlation
import argparse
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
BLUE = "#176B87"
TEAL = "#238575"
GOLD = "#D18431"
INK = "#193343"
GRAY = "#667788"
GRID = "#DDE6EA"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.labelcolor": INK, "axes.titlecolor": INK,
    "text.color": INK, "xtick.color": GRAY, "ytick.color": GRAY,
    "axes.edgecolor": GRID, "figure.facecolor": "#F4F8FA",
    "axes.facecolor": "white", "axes.titleweight": "bold",
})


def records(path, sheet, width):
    with path.open("rb") as file:
        book = load_workbook(file, read_only=True, data_only=True)
        try:
            return list(book[sheet].iter_rows(max_col=width, values_only=True))
        finally:
            book.close()


def money(value, _):
    return f"{value:,.0f}"


def compact(value, _):
    if abs(value) >= 1_000_000:
        return f"{value / 1_000_000:g}M"
    if abs(value) >= 1_000:
        return f"{value / 1_000:g}k"
    return f"{value:g}"


def new_figure(title, subtitle, shape=(1, 2), size=(12, 6)):
    fig, axes = plt.subplots(*shape, figsize=size, squeeze=False)
    fig.text(0.065, 0.925, title, fontsize=21, weight="bold")
    fig.text(0.065, 0.875, subtitle, fontsize=10.5, color=GRAY)
    fig.subplots_adjust(left=0.095, right=0.955, top=0.78, bottom=0.16,
                        wspace=0.35, hspace=0.60)
    for ax in axes.flat:
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=GRID, linewidth=0.7)
    return fig, axes.flat


def save(fig, out, name, source):
    fig.text(0.065, 0.035, source, fontsize=8.5, color=GRAY)
    fig.savefig(out / name, dpi=145, facecolor=fig.get_facecolor())
    plt.close(fig)


def grouped(rows, field, value):
    totals = defaultdict(float)
    for row in rows:
        totals[row[field]] += row[value]
    return sorted(totals.items(), key=lambda item: item[1], reverse=True)


def horizontal(ax, groups, title, xlabel, color=BLUE):
    groups = list(reversed(groups))
    ax.barh([k for k, _ in groups], [v for _, v in groups], color=color)
    ax.set_title(title, loc="left", pad=10)
    ax.set_xlabel(xlabel)
    ax.xaxis.set_major_formatter(FuncFormatter(compact))
    ax.grid(False)
    ax.grid(axis="x", color=GRID, linewidth=0.7)


def monthly(root, out):
    rows = records(root / "excel/06-monthly-sales-profit.xlsx", "12_Month_Sales", 4)
    assert rows[0] == ("Month", "Sales (INR)", "Expenses (INR)", "Profit (INR)")
    data = rows[1:]
    assert len(data) == 12 and all(r[1] - r[2] == r[3] for r in data)
    sales, expenses, profit = (sum(r[j] for r in data) for j in (1, 2, 3))
    labels = [r[0][:3] for r in data]
    x = list(range(len(data)))
    fig, (ax, bx) = new_figure(
        "Monthly sales & profitability",
        f"12 months  |  Sales INR {sales:,.0f}  |  Expenses INR {expenses:,.0f}  |  Profit INR {profit:,.0f}  |  Margin {profit/sales:.1%}",
        size=(13, 5.8))
    ax.plot(x, [r[1] for r in data], marker="o", color=BLUE, label="Sales")
    ax.plot(x, [r[2] for r in data], marker="o", color=GOLD, label="Expenses")
    ax.set(xticks=x, xticklabels=labels, ylabel="INR", ylim=(0, max(r[1] for r in data)*1.15))
    ax.set_title("Sales and expenses by month", loc="left", pad=10)
    ax.yaxis.set_major_formatter(FuncFormatter(money))
    ax.legend(frameon=False)
    bx.bar(x, [r[3] for r in data], color=[TEAL if r[0] != "December" else BLUE for r in data])
    bx.set(xticks=x, xticklabels=labels, ylabel="INR")
    bx.set_title("Recorded monthly profit", loc="left", pad=10)
    bx.yaxis.set_major_formatter(FuncFormatter(money))
    save(fig, out, "monthly-sales.png",
         "Source: 06-monthly-sales-profit.xlsx / 12_Month_Sales | AI-assisted data-derived preview, not an Excel screenshot.")
    print(f"Monthly: {len(data)} rows; sales={sales}; expenses={expenses}; profit={profit}")


def sales_groups(root, out):
    path = root / "excel/07-sales-project-and-target-analysis.xlsx"
    rows = records(path, "Sales_Data", 5)
    assert rows[0] == ("Product", "Category", "Region", "Sales_Amount", "Units_Sold")
    data = [r for r in rows[1:] if r[0] and r[2] and isinstance(r[3], (int, float))]
    assert len(data) == 28
    total = sum(r[3] for r in data)
    targets = [r for r in records(path, "Target_Achievement", 4)[1:]
               if isinstance(r[1], (int, float)) and isinstance(r[2], (int, float)) and r[1] > 0]
    assert len(targets) == 4
    fig, (ax, bx, cx, dx) = new_figure(
        "Sales breakdown & target achievement",
        f"28 product-region records  |  Total recorded sales {total:,.0f}  |  Four performance targets",
        shape=(2, 2), size=(13.5, 9.0))
    fig.subplots_adjust(left=0.20, right=0.94, wspace=0.56, hspace=0.66, top=0.80, bottom=0.18)
    horizontal(ax, grouped(data, 1, 3), "Sales by category", "Sales amount (source units)")
    horizontal(bx, grouped(data, 2, 3), "Sales by region", "Sales amount (source units)", TEAL)
    ranked = grouped(data, 0, 3)
    cum = 0
    xs, percentages = [], []
    for label, value in ranked:
        cum += value
        xs.append(label)
        percentages.append(cum/total)
    cx.plot(range(len(xs)), percentages, marker="o", color=BLUE)
    short_names = {"Laptop Pro": "Laptop", "27-inch Monitor": "Monitor", "Office Chair": "Office chair", "Standing Desk": "Desk", "Mechanical Keyboard": "Keyboard", "Wireless Mouse": "Mouse"}
    short = [short_names.get(label, label) for label in xs]
    cx.set(xticks=range(len(xs)), xticklabels=short, ylim=(0, 1.08), ylabel="Cumulative share")
    cx.tick_params(axis="x", rotation=32)
    cx.yaxis.set_major_formatter(PercentFormatter(1))
    cx.axhline(0.8, color=GOLD, linestyle="--", linewidth=1.4)
    cx.set_title("Product sales concentration", loc="left", pad=10)
    ratios = [(r[0], r[2]/r[1]) for r in targets]
    ratios.reverse()
    dx.barh([k for k, _ in ratios], [v for _, v in ratios], color=TEAL)
    dx.axvline(1, color=GOLD, linestyle="--")
    dx.set_title("Actual vs target", loc="left", pad=10)
    dx.set_xlabel("Actual / target (dashed = 100%)")
    dx.xaxis.set_major_formatter(PercentFormatter(1))
    dx.grid(False); dx.grid(axis="x", color=GRID, linewidth=0.7)
    save(fig, out, "sales-breakdown.png",
         "Source: 07-sales-project-and-target-analysis.xlsx / Sales_Data, Target_Achievement | AI-assisted data-derived preview.")
    print(f"Sales breakdown: {len(data)} rows; total={total}; targets={len(targets)}")


def regression(root, out):
    rows = records(root / "excel/08-regression-what-if-analysis.xlsx", "Regression_Sales_Data", 11)
    expected = ("Order_ID", "Date", "Customer_Name", "Region", "Category", "Product_Name",
                "Units_Sold", "Unit_Price", "Sales", "Advertising_Spend", "Profit")
    assert rows[0] == expected
    data = [r for r in rows[1:] if isinstance(r[0], str) and r[0].startswith("ORD-")]
    assert len(data) == len({r[0] for r in data}) == 55
    assert all(isinstance(r[j], (int, float)) and math.isfinite(r[j])
               for r in data for j in range(6, 11))
    xs, ys = [r[9] for r in data], [r[8] for r in data]
    corr = correlation(xs, ys)
    fig, (ax, bx) = new_figure(
        "Order-level sales exploration",
        f"55 unique order records  |  Sales {sum(ys):,.0f} (source units)  |  Advertising–sales correlation r = {corr:.3f}",
        size=(13, 5.8))
    ax.scatter(xs, ys, color=BLUE, alpha=0.75, edgecolors="white", linewidths=0.6)
    ax.set_title("Advertising spend vs sales", loc="left", pad=10)
    ax.set_xlabel("Advertising spend (source units)")
    ax.set_ylabel("Sales (source units)")
    ax.xaxis.set_major_formatter(FuncFormatter(compact))
    ax.yaxis.set_major_formatter(FuncFormatter(compact))
    horizontal(bx, grouped(data, 4, 8), "Sales by category", "Sales (source units)", TEAL)
    save(fig, out, "regression-sales.png",
         "Source: 08-regression-what-if-analysis.xlsx / Regression_Sales_Data | Descriptive association, not evidence of causation or a forecast.")
    print(f"Order exploration: {len(data)} unique rows; r={corr:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "previews")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    monthly(ROOT, args.output_dir)
    sales_groups(ROOT, args.output_dir)
    regression(ROOT, args.output_dir)


if __name__ == "__main__":
    main()
