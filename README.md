# Overdue Books Script

This script reads a CSV of borrowed books, identifies overdue and unreturned books, and writes the results to a new CSV file.

## Requirements

- Python 3.9+
- pandas
- numpy
- pytest (for tests)

## Install dependencies

```bash
pip install -r requirements.txt
```

## Usage
```bash
python is_overdue.py input.csv
```

## Optional output file
```bash
python is_overdue.py input.csv -o overdue_books.csv
```

## Required Input Columns

- book_id
- borrower_id
- due_date
- returned

## Tests

```bash
pytest -q
```
