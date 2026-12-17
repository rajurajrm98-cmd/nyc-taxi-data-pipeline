# NYC Taxi Data Pipeline

![CI](https://github.com/rajurajrm98-cmd/nyc-taxi-data-pipeline/actions/workflows/ci.yml/badge.svg)

A small PySpark project that cleans NYC taxi trip data, with automated tests running on GitHub Actions.

## Cleaning rules (Silver layer)

- Remove duplicate rows
- Drop rows missing pickup time, dropoff time or fare
- Keep only trips with a fare above 0 and a distance above 0
- Keep only trips where dropoff is after pickup

## Project structure

- `pipeline/cleaning.py`: cleaning logic
- `tests/test_cleaning.py`: unit test
- `.github/workflows/ci.yml`: CI workflow

## Run locally

Requires Python and Java.

```bash
pip install -r requirements.txt
python -m pytest
```
