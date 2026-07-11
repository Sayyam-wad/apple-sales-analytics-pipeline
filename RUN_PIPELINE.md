# Run the Apple Sales Pipeline End to End

This guide documents the exact sequence to start the project from a fresh setup and run the full Apple Sales Pipeline.

## 1. Start the Docker containers

From the project root, run:

```bash
docker compose up -d
```

Expected output:
- PostgreSQL container starts
- Airflow container starts
- The Airflow standalone webserver and scheduler begin running

Quick verification:

```bash
docker ps
```

Expected output:
- apple-postgres should be running
- apple-airflow should be running

## 2. Verify PostgreSQL is healthy

Check the PostgreSQL container status:

```bash
docker compose ps
```

Expected output:
- The postgres service should show as running
- The health status should be healthy

You can also verify the database directly:

```bash
docker exec -it apple-postgres psql -U postgres -d apple_sales -c "\dt"
```

Expected output:
- The raw tables should be visible if initialization has completed

## 3. Verify Airflow is running

Check the Airflow container:

```bash
docker compose ps
```

Expected output:
- The airflow service should show as running

Open the Airflow UI in your browser:

```text
http://localhost:8080
```

You can also confirm the Airflow webserver is responding:

```bash
curl http://localhost:8080/health
```

Expected output:
- A healthy response from the Airflow webserver

## 4. Trigger the DAG

From the project root, trigger the DAG using the Airflow CLI:

```bash
docker exec -it apple-airflow airflow dags trigger sales_pipeline
```

Expected output:
- A successful trigger response indicating the DAG run has started

## 5. Monitor DAG progress

Open the Airflow UI and navigate to the sales_pipeline DAG.

You can also monitor task progress from the Airflow Graph View.

You can also inspect the DAG state from the terminal:

```bash
docker exec -it apple-airflow airflow dags list-runs -d sales_pipeline
```

Expected output:
- A list of DAG runs showing the latest execution status

## 6. View task logs

To inspect logs for a specific task, use:

```bash
docker exec -it apple-airflow airflow tasks logs sales_pipeline generate_sales_data 1
```

Replace the task ID and run ID as needed. For example:

```bash
docker exec -it apple-airflow airflow tasks logs sales_pipeline load_to_postgres 1
```

```bash
docker exec -it apple-airflow airflow tasks logs sales_pipeline run_dbt_models 1
```

Expected output:
- Task execution logs from the selected step

## 7. Verify raw PostgreSQL tables

Once the pipeline has run the loading step, verify that the raw tables contain rows:

```bash
docker exec -it apple-postgres psql -U postgres -d apple_sales -c "SELECT 'raw_delhi_sales' AS table_name, COUNT(*) AS row_count FROM raw_delhi_sales UNION ALL SELECT 'raw_noida_sales', COUNT(*) FROM raw_noida_sales UNION ALL SELECT 'raw_pune_sales', COUNT(*) FROM raw_pune_sales UNION ALL SELECT 'raw_hyderabad_sales', COUNT(*) FROM raw_hyderabad_sales;"
```

Expected output:
- Each raw table should report a positive row count

## 8. Run dbt manually for debugging

If you need to debug dbt outside the DAG, enter the dbt project directory and run:

On the host machine:

```bash
docker exec -it apple-airflow bash
```

Inside the Airflow container:

```bash
cd /opt/airflow/project/dbt
dbt debug --project-dir . --profiles-dir .
```

Then run the full build manually:

On the host machine:

```bash
docker exec -it apple-airflow bash
```

Inside the Airflow container:

```bash
cd /opt/airflow/project/dbt
dbt build --project-dir . --profiles-dir .
```

Expected output:
- dbt completes successfully and builds the staging, dimension, and fact models

## 9. Verify dbt models

After the dbt build completes, verify that the models contain rows:

```bash
docker exec -it apple-postgres psql -U postgres -d apple_sales -c "SELECT 'dim_customer' AS model_name, COUNT(*) AS row_count FROM dim_customer UNION ALL SELECT 'dim_product', COUNT(*) FROM dim_product UNION ALL SELECT 'fact_sales', COUNT(*) FROM fact_sales;"
```

Expected output:
- Each model should report a positive row count

## 10. Common troubleshooting commands

### Check Docker container logs

```bash
docker compose logs airflow
```

```bash
docker compose logs postgres
```

### Restart the stack

```bash
docker compose down
docker compose up -d
```

### Re-run the DAG after a failure

```bash
docker exec -it apple-airflow airflow dags trigger sales_pipeline
```

### Inspect the Airflow scheduler status

```bash
docker exec -it apple-airflow airflow jobs check
```

### Verify the project mount inside Airflow

On the host machine:

```bash
docker exec -it apple-airflow bash
```

Inside the Airflow container:

```bash
ls /opt/airflow/project
```

Expected output:
- The project files, dbt directory, scripts, airflow directory, and data directory should be visible.

### View the latest task logs

```bash
docker exec apple-airflow find /opt/airflow/logs -type f
```

Expected output:
- A list of Airflow task log files under /opt/airflow/logs.
- These files can be used to debug failed DAG runs and individual tasks.
