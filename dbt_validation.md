# dbt Validation Guide

This document describes how to validate the dbt project for the Apple Sales Pipeline inside the Airflow container.

## 1. Verify dbt is installed inside the Airflow container

Run the following command from the Airflow container shell:

```bash
dbt --version
```

A successful response should print the installed dbt version and related package information.

## 2. Verify the database connection

From the dbt project directory, run:

```bash
cd /opt/airflow/project/dbt
dbt debug --project-dir . --profiles-dir .
```

This command checks:
- that the dbt project is found
- that the profiles file is available
- that dbt can connect to PostgreSQL using the configured credentials

A successful run should show that the connection to the target database is established.

## 3. Run the dbt build

Execute the full build from the dbt project directory:

```bash
cd /opt/airflow/project/dbt
dbt build --project-dir . --profiles-dir .
```

This will run the staging, dimension, and fact models defined in the project.

## 4. Verify the created models

After a successful build, confirm that the models were created in PostgreSQL.

### Check the customer dimension

```sql
SELECT COUNT(*) AS customer_count
FROM dim_customer;
```

### Check the product dimension

```sql
SELECT COUNT(*) AS product_count
FROM dim_product;
```

### Check the sales fact table

```sql
SELECT COUNT(*) AS fact_sales_count
FROM fact_sales;
```

You can also inspect a sample of each table:

```sql
SELECT *
FROM dim_customer
LIMIT 10;
```

```sql
SELECT *
FROM dim_product
LIMIT 10;
```

```sql
SELECT *
FROM fact_sales
LIMIT 10;
```

## 5. What a successful build should produce

A successful dbt build should:
- create or update the staging models
- create or update the dimension models
- create or update the fact model
- run any configured tests successfully
- produce no dbt errors or connection failures

## 6. Common errors and how to address them

### profiles.yml not found

Symptoms:
- dbt reports that the profiles file cannot be found.

Resolution:
- Ensure the file exists in the dbt project directory.
- Run dbt with the correct profiles directory:

```bash
dbt build --project-dir . --profiles-dir .
```

### PostgreSQL connection failure

Symptoms:
- dbt debug fails while trying to connect to PostgreSQL.

Resolution:
- Confirm PostgreSQL is running.
- Verify the credentials in profiles.yml.
- Confirm that the database name, host, port, user, and password are correct.

### Source tables missing

Symptoms:
- dbt fails because the source tables do not exist.

Resolution:
- Ensure the raw tables have been created in PostgreSQL.
- Confirm the table names match the source definitions in sources.yml.

### Model dependency failures

Symptoms:
- dbt stops due to missing references or failed upstream models.

Resolution:
- Check the staging and dimension model dependencies.
- Ensure all referenced models exist and compile successfully.
- Review dbt error output for the specific failing model.
