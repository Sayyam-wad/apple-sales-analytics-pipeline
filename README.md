# Apple Sales Analytics Pipeline

An end-to-end data engineering project that simulates Apple retail sales across multiple cities. The pipeline generates synthetic sales data, orchestrates the ETL workflow using Apache Airflow, transforms raw data into a star schema using dbt, stores it in PostgreSQL, and presents interactive business dashboards using Apache Superset.

---

## Overview

This project demonstrates a modern ELT pipeline built using industry-standard data engineering tools. It automates the complete workflow from synthetic data generation to business reporting.

The pipeline performs the following steps:

- Generates realistic customer and transaction data
- Loads raw datasets into PostgreSQL
- Validates the loaded data
- Transforms data using dbt
- Builds dimension and fact tables
- Creates a reporting model for analytics
- Visualizes insights through Apache Superset dashboards

---

## Architecture

```
Python Data Generators
        │
        ▼
Raw CSV Files
        │
        ▼
PostgreSQL
        │
        ▼
dbt Models
        │
        ▼
Star Schema
        │
        ▼
report_sales
        │
        ▼
Apache Superset Dashboards
```

---

## Features

- Synthetic customer and sales data generation
- Automated ETL orchestration using Apache Airflow
- PostgreSQL data warehouse
- dbt transformation pipeline
- Star schema dimensional modelling
- Data validation scripts
- Interactive Apache Superset dashboards
- Dockerized deployment

---

## Technology Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Workflow Orchestration | Apache Airflow |
| Data Warehouse | PostgreSQL |
| Data Transformation | dbt Core |
| Business Intelligence | Apache Superset |
| Containerization | Docker |
| Data Processing | Pandas |
| Fake Data Generation | Faker |

---

## Repository Structure

```
apple-sales-pipeline
│
├── airflow/
│   └── dags/
│
├── dbt/
│   └── models/
│
├── data/
│   ├── master/
│   └── raw/
│
├── postgres/
│
├── scripts/
│   ├── generators/
│   ├── utils/
│   ├── generate_data.py
│   ├── load_to_postgres.py
│   ├── verify_raw_tables.py
│   └── verify_dbt_models.py
│
├── superset/
│   ├── dashboards/
│   └── config/
│
├── docker-compose.yml
├── RUN_PIPELINE.md
└── README.md
```

---

## Pipeline Workflow

The Airflow DAG automates the complete workflow.

```
Generate Sales Data
        │
        ▼
Load Data into PostgreSQL
        │
        ▼
Verify Raw Tables
        │
        ▼
Run dbt Models
        │
        ▼
Verify dbt Models
        │
        ▼
Refresh Superset
```

---

## Data Warehouse Design

The warehouse follows a star schema.

### Dimension Tables

- `dim_customer`
- `dim_product`

### Fact Table

- `fact_sales`

### Reporting Model

- `report_sales`

The `report_sales` model joins the fact table with the dimensions and serves as the primary dataset for Apache Superset.

---

## Dashboards

### Dashboard 1 – Product & Sales Analytics

Provides an overview of overall sales performance and product-level insights.
![alt text](image.png)
![alt text](image-1.png)
Visualizations include:

- Total Revenue
- Total Orders
- Average Order Value
- Revenue by Product
- Units Sold by Product
- Revenue Contribution by Category

---

### Dashboard 2 – City Performance Comparison

Compares business performance across multiple cities.
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)
Visualizations include:

- Total Revenue
- Total Orders
- Average Order Value
- Revenue by City
- Category-wise Revenue by City
- Average Order Value by City

---

## Running the Project

Clone the repository.

```bash
git clone <repository-url>
cd apple-sales-pipeline
```

Start the services.

```bash
docker compose up -d
```

Open the applications:

Airflow

```
http://localhost:8080
```

Superset

```
http://localhost:8088
```

Trigger the `sales_pipeline` DAG from Airflow to execute the complete pipeline.

For detailed setup and execution instructions, refer to **RUN_PIPELINE.md**.

---

## Dashboard Import

Exported Apache Superset dashboards are available in:

```
superset/dashboards/
```

Import the dashboard ZIP files into Superset after configuring the PostgreSQL connection.

---

## Future Improvements

- Incremental dbt models
- Automated dashboard refresh
- CI/CD using GitHub Actions
- Cloud deployment
- Data quality tests
- Historical trend analysis
- Sales forecasting

---

## Skills Demonstrated

- Python
- SQL
- Apache Airflow
- PostgreSQL
- dbt
- Apache Superset
- Docker
- ETL / ELT Pipeline Development
- Data Warehouse Design
- Star Schema Modelling
- Business Intelligence

---

## Author

**Sayyam Wadhwa** **Saanvi Wadhwa**

Computer Engineering Undergraduate  
Thapar Institute of Engineering and Technology