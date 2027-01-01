# Course shop regression checks

Four automated checks on a small local mock of a Stars purchase.
It does not use real Telegram, accounts or money.

## Setup
Needs Python 3 (tested with 3.13).

    pip install -r requirements.txt

## Run all four checks
Run this inside the project folder:

    python -m pytest -v

## Files
- shop.py: the mock shop
- test_shop.py: the four checks
- test_data.py: synthetic test data
- requirements.txt: dependencies

## Test data
Each check gets a new Shop from the fixture, so data resets automatically.
No environment variables or config files are needed.
