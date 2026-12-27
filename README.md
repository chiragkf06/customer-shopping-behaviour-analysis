# Customer Shopping Behaviour Analysis

An end-to-end data analysis of 3,900 customer purchases using Python, MySQL and Power BI.

![Power BI dashboard](images/dashboard.png)

## Objective

Turn raw purchase records into insights that support decisions on products, customers, subscriptions and discounts.

## Workflow

1. **Python (pandas):** explored and cleaned the data.
2. **MySQL:** stored the cleaned table and answered 10 business questions with SQL.
3. **Power BI:** built an interactive dashboard.
4. **Report and presentation:** summarised findings and recommendations.

## Dataset

3,900 rows and 18 columns, one purchase per customer: demographics, item and category, amount (USD), season, size, colour, review rating, subscription, shipping, discounts and purchase frequency.

## Data preparation

- Filled 37 missing review ratings with the category median
- Converted column names to snake case
- Created `age_group` and `purchase_frequency_days`
- Dropped `promo_code_used`, which duplicated `discount_applied`

## Business questions

Revenue by gender and age group, high-spending discount users, top-rated products, shipping type comparison, subscriber behaviour, discount-dependent products, customer segmentation, top products per category and repeat buyers.

## Key findings

| Measure | Result |
| --- | --- |
| Total revenue | $233,081 |
| Average purchase | $59.76 |
| Average review rating | 3.75 |
| Clothing and Accessories share of revenue | about 77% |
| Customers who subscribe | 27% |
| Loyal customers (more than 10 previous purchases) | 3,116 (about 80%) |

## Recommendations

- Keep popular Clothing and Accessories items well stocked.
- Test subscription benefits and reward loyal customers.
- Test smaller discounts and monitor sales and margin.
- Bundle Footwear and Outerwear with popular Clothing items.

## Project structure

```
data/        raw CSV file
scripts/     Python cleaning and MySQL loading
sql/         business queries
dashboard/   Power BI file
reports/     PDF report and presentation
images/      dashboard screenshot
```

## How to run

1. Create the database in MySQL: `CREATE DATABASE shopping_behaviour;`
2. Install packages: `pip install -r requirements.txt`
3. Run `python scripts/shopping_behaviour_analysis.py` and enter your MySQL password when asked. The script assumes user `root` on `localhost:3306`.
4. Run `sql/shopping_analysis_queries.sql` in MySQL.
5. Open the `.pbix` file in `dashboard/` with Power BI Desktop.

## Limitations

- No purchase dates, so trends over time cannot be studied.
- One purchase per customer, so revenue is not lifetime value.
- No female customer is recorded as a subscriber or discount user. This should be checked before comparing genders.
