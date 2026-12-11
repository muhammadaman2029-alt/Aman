# Systematic Review Screening & Deduplication Utility

An open-source Python tool for normalizing and deduplicating literature search exports across biomedical databases prior to screening.

## Features
- Normalizes title, author, year, and DOI fields across exported CSV files.
- Flags duplicate records by matching DOIs and normalized titles.
- Exports clean CSV files ready for screening and data extraction.

## Usage
```bash
python clean_records.py --input exports.csv --output cleaned.csv
