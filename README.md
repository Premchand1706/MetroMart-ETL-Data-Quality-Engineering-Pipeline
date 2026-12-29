# MetroMart – ETL & Data Quality Engineering Pipeline

## Project Overview

MetroMart is a retail data engineering project designed to process raw retail datasets and transform them into clean, structured, and analytics-ready data.

The project implements a local ETL pipeline using Python and PySpark. It focuses on data ingestion, data cleaning, validation, standardisation, deduplication, transformation, and data quality monitoring.

The pipeline also separates valid and rejected records and stores curated datasets in compressed Parquet format.

## Project Objectives

- Ingest raw retail data from multiple sources.
- Perform schema and data validation.
- Clean and standardise inconsistent records.
- Identify and remove duplicate records.
- Handle missing and invalid values.
- Separate valid and rejected records.
- Transform raw data into structured datasets.
- Generate data quality metrics and reports.
- Store processed data in Parquet format.
- Simulate incremental and streaming data processing locally.

## My Role

**ETL & Data Quality Engineer**

Responsibilities:

- Designed and implemented ETL processing workflows.
- Developed data cleaning and standardisation logic.
- Implemented schema validation and deduplication.
- Created valid and rejected record separation.
- Applied data transformation and validation rules.
- Worked on data quality metrics and automated testing.
- Prepared curated datasets for downstream analytics.

## Technology Stack

| Technology         | Purpose                        |
| ------------------ | ------------------------------ |
| Python             | ETL development and automation |
| PySpark            | Distributed data processing    |
| SQL                | Data querying and validation   |
| Pandas             | Data inspection and processing |
| Parquet            | Curated data storage           |
| JSON / CSV         | Input data formats             |
| Pytest             | Automated testing              |
| Visual Studio Code | Development environment        |
| Git & GitHub       | Version control                |

## Dataset Description

The project uses synthetic retail datasets representing different business operations.

| Dataset          | Description                       |
| ---------------- | --------------------------------- |
| Orders           | Customer order information        |
| Payments         | Payment transaction details       |
| Inventory Events | Inventory movement records        |
| Delivery Events  | Shipment and delivery information |
| Customer Master  | Customer reference information    |
| Stream Events    | Simulated real-time retail events |

The datasets include intentionally introduced duplicates, missing values, invalid records, and inconsistent data to test the pipeline's data quality capabilities.

## ETL Pipeline Architecture

```text
              RAW DATA SOURCES
                     |
          CSV / JSON Retail Data
                     |
                     v
              DATA INGESTION
                     |
                     v
             SCHEMA VALIDATION
                     |
                     v
          DATA CLEANING & STANDARDISATION
                     |
                     v
             DEDUPLICATION
                     |
                     v
            DATA TRANSFORMATION
                     |
                     v
              DATA VALIDATION
                     |
              +------+------+
              |             |
              v             v
         VALID DATA    REJECTED DATA
              |
              v
        CURATED PARQUET
              |
              v
       DATA QUALITY METRICS
              |
              v
        ANALYTICS-READY DATA
```

## Key Features

### 1. Data Ingestion

- Reads raw retail datasets in CSV and JSON formats.
- Supports multiple business data sources.
- Handles structured and semi-structured input data.

### 2. Data Cleaning

- Handles missing and invalid values.
- Standardises data formats.
- Validates identifiers, timestamps, and numerical fields.
- Applies predefined business validation rules.

### 3. Deduplication

- Identifies duplicate records.
- Removes repeated records based on defined keys.
- Helps maintain data consistency.

### 4. Data Transformation

- Applies business transformation rules.
- Standardises data types and formats.
- Prepares structured datasets for further analysis.

### 5. Data Quality Management

- Separates valid and rejected records.
- Tracks validation failures.
- Generates data quality metrics.
- Supports automated validation tests.

### 6. Curated Data Storage

- Stores processed datasets in Parquet format.
- Uses compression to reduce storage requirements.
- Organises outputs for downstream analytics.

### 7. Incremental and Streaming Simulation

- Simulates incremental data processing.
- Processes sample streaming events locally.
- Handles duplicate and invalid event scenarios.

## Project Structure

```text
metromart-etl-data-quality/
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── curated/
│   └── rejected/
│
├── src/
│   ├── ingestion/
│   ├── transformations/
│   ├── validation/
│   ├── quality/
│   └── streaming/
│
├── tests/
│
├── logs/
│
├── reports/
│
├── docs/
│
├── run_pipeline.py
├── requirements.txt
├── README.md
└── .gitignore
```

*The folder structure above describes the intended organisation; adjust it to match the actual repository.*

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Java (compatible with your PySpark version)
- Visual Studio Code
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/metromart-etl-data-quality.git
cd metromart-etl-data-quality
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the ETL Pipeline

```bash
python run_pipeline.py
```

### 5. Run Automated Tests

```bash
pytest -v
```

## Expected Outputs

Depending on the implemented pipeline modules, outputs include:

- Cleaned and transformed datasets.
- Valid records.
- Rejected records with validation reasons.
- Curated Parquet files.
- Data quality metrics.
- Pipeline execution logs.
- Automated test results.

## Data Quality Checks

The pipeline is designed to check:

- Missing required fields.
- Invalid identifiers.
- Incorrect data types.
- Invalid timestamps.
- Negative or invalid numerical values.
- Duplicate records.
- Invalid business statuses.
- Data consistency across related datasets.

## Project Scope and Limitations

This project is developed as a local data engineering implementation using Python and PySpark.

It simulates selected data lake and data processing workflows without requiring an active AWS account. Actual AWS services such as Amazon S3, AWS Glue, Amazon Kinesis, and Amazon Redshift are not claimed as deployed or configured.

## Learning Outcomes

- Practical understanding of ETL pipeline development.
- Experience processing retail datasets using PySpark.
- Understanding of data validation and data quality management.
- Working with CSV, JSON, and Parquet formats.
- Implementing data cleaning and deduplication.
- Understanding incremental and streaming data processing concepts.
- Writing automated tests for data engineering workflows.

##
