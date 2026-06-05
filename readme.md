## Promptlyhealth Exercise


# Overview
This project is an ETL pipeline using SQLite that processes raw patient data from a CSV file, applies data quality validation, and transforms it into a simplified FHIR-like patient model.

It includes:

* Raw ingestion from CSV
* Transformation into FHIR structure
* Data quality checks and KPIs

# Tech Stack

* Python 3.x
* SQLite
* CSV

# Project Structure

![ETL Pipeline](doc/img/stucture.png)

# ETL Flow
 CSV -> patient (Sqlite table) -> fhir_patient (Sqlite table) -> Tests

 * CSV: source data
 * patient (Sqlite table): Table with all data from CSV
 * fhir_patient (Sqlite table): Table if filtered data from patient table (without data that not contains correct email or birth_date)

# How to Run
1. Install python
1. Install Sqlite
1. Run ingest_patient.py

# Future Improvements
* Add logging + monitoring
* Add unit tests for ETL
* Add incremental loads