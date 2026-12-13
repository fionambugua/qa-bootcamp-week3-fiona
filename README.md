# QA Bootcamp: Week 3

This repository contains my Week 3 QA Bootcamp exercises, covering Python basics, pytest, API testing, fixtures and SQLite data-quality testing.

## What's in here

| Folder | What's inside |
|---|---|
| `data/` | SQLite database (`shop.db`) |
| `sql/` | SQL data-quality queries |
| `python_basics/` | Python practice scripts |
| `src/` | Application code under test |
| `tests/` | Pytest test cases and fixtures |

## Requirements

- Python 3.9 or newer
- pip
- pytest
- requests

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
pip install requests
```

## Running the tests

Run the complete test suite:

```bash
pytest -v
```

Run individual test files:

```bash
pytest tests/test_pytest_basics.py -v
pytest tests/test_profile_validator.py -v
pytest tests/test_api.py -v
pytest tests/test_cart.py -v
pytest tests/test_shop_data.py -v
```

For detailed fixture output:

```bash
pytest tests/test_fixture_demo.py -v -s
```

## Week 3 – Day 13: Pytest and API Testing

### Pytest basics
- Created basic pytest tests.
- Practised test assertions and test execution.
- Used parametrization to test multiple profile notification scenarios.

### API testing
- Used the Python `requests` library to send GET requests.
- Tested the products endpoint.
- Checked HTTP status codes, response data and product information.

### Fixtures
- Created pytest fixtures in `tests/conftest.py`.
- Implemented a cart fixture that creates a cart before testing and deletes it afterwards.
- Implemented a read-only SQLite database fixture that closes the connection after testing.

### Cart testing
- Tested successful product addition to a cart.
- Tested adding a product without providing quantity.

### Database quality testing
Implemented two SQL-based tests:

1. Every order must belong to an existing customer.
2. No two customers should share an email address.

### Known findings

The latest full test run produced:

- 10 passed
- 3 failed

The outstanding findings are:

1. The missing-quantity cart test receives HTTP 404 instead of the expected HTTP 422.
2. Three orders reference customer IDs that do not exist.
3. Two customer email addresses have duplicate records.

The database tests identified existing data-quality issues. The database was not modified.

## Evidence

Screenshots of test execution and results are retained as part of the Day 13 submission.