# Data Dictionary - Day 2

## Table: dim_fund
* `amfi_code`: Unique identification code for the mutual fund scheme (Primary Key).
* `fund_house`: Name of the Asset Management Company (AMC).
* `scheme_name`: Full name of the mutual fund scheme.

## Table: fact_nav
* `amfi_code`: Foreign key referencing dim_fund.
* `date`: Valuation date for the NAV.
* `nav`: Net Asset Value of the fund on that date.