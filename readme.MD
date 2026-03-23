# Order Data Processor

A small Python project to practice reading files, processing nested data, and generating useful summaries from order records.

## What this project does

This project reads:

- order data from a JSON file
- customer data from a CSV file

Then it processes the data to generate summaries such as:

- total cost of each order
- total spend by each customer
- products grouped by customer

## Why I built this

I built this project to strengthen my Python fundamentals through practical data-processing work.

This project helped me practice:

- file handling
- JSON reading
- CSV reading
- nested list/dictionary processing
- grouping and aggregation
- safer handling of missing data
- organizing code across multiple files

## Project structure

```text
project_recap/
│
├── data/
│   ├── order.json
│   └── customer.csv
│
├── reader.py
├── csv_reader.py
├── processor.py
├── customer_spend.py
├── product_group_customer.py
├── main.py
└── README.md