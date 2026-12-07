# E-Commerce Conversion Rate Analysis

**CODTECH Internship — Data Science & Analytics**

## Project details

- Intern ID: `ADD YOUR INTERN ID`
- Full name: Vaishnavi B
- Internship duration: `ADD NUMBER OF WEEKS`
- Project name: E-Commerce Conversion Rate Analysis

## Project scope

Analyze session-level e-commerce data to understand how visitors move through the purchase funnel (product view → add to cart → checkout → purchase) and how the conversion rate varies by traffic channel, device and month.

## Dataset

`ecommerce_data.csv` contains 6,000 sample sessions with these columns: `session_id`, `date`, `channel`, `device`, `viewed_product`, `added_to_cart`, `started_checkout`, `purchased`, `order_value`.

## Methodology

1. Load and clean the data with pandas.
2. Build the overall purchase funnel and compute the conversion rate (purchases ÷ sessions).
3. Compare conversion rate, cart-to-purchase rate and average order value by channel, device and month.
4. Visualize the results with matplotlib and export summary tables.

## Key findings

- Overall conversion rate: **9.87%**
- Best channel: **Direct (12.94%)**, followed by Email (12.58%); Social Media is lowest (6.80%).
- Best device: **Desktop (14.00%)**; Mobile converts at 7.60%, so mobile checkout is the biggest improvement opportunity.
- Conversion peaks in **November 2025 (12.69%)**, the festive-season period.

## Project structure

```
├── ecommerce_conversion_analysis.py
├── ecommerce_data.csv
├── requirements.txt
├── README.md
└── outputs/
    ├── funnel_chart.png
    ├── conversion_by_channel.png
    ├── conversion_by_device.png
    ├── monthly_conversion_trend.png
    ├── channel_summary.csv
    ├── device_summary.csv
    └── monthly_summary.csv
```

## How to run

```
pip install -r requirements.txt
python ecommerce_conversion_analysis.py
```

Charts and summary tables are saved in the `outputs/` folder.

## Tools used

Python, pandas, matplotlib
