from __future__ import annotations

from datetime import datetime
from pathlib import Path

from airflow import DAG
from airflow.operators.python import PythonOperator

from glue_jobs.catalog_register_job import run as run_catalog_register
from glue_jobs.processed_to_curated_job import run as run_processed_to_curated
from glue_jobs.raw_to_processed_job import run as run_raw_to_processed
from src.ingestion.run_ingestion import run as run_ingestion
from src.warehouse.build_load_plan import run as run_redshift_plan


ROOT = Path(__file__).resolve().parents[1]


with DAG(
    dag_id="myanmar_cloud_data_platform",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["aws", "data-engineering", "portfolio"],
) as dag:
    ingest = PythonOperator(
        task_id="land_batch_data_to_raw",
        python_callable=run_ingestion,
        op_args=[ROOT],
    )

    raw_to_processed = PythonOperator(
        task_id="glue_raw_to_processed",
        python_callable=run_raw_to_processed,
        op_args=[ROOT, "{{ ds }}"],
    )

    processed_to_curated = PythonOperator(
        task_id="glue_processed_to_curated",
        python_callable=run_processed_to_curated,
        op_args=[ROOT, "{{ ds }}"],
    )

    register_catalog = PythonOperator(
        task_id="register_glue_catalog",
        python_callable=run_catalog_register,
        op_args=[ROOT, "{{ ds }}"],
    )

    build_redshift_plan = PythonOperator(
        task_id="build_redshift_copy_plan",
        python_callable=run_redshift_plan,
        op_args=[ROOT, "{{ ds }}"],
    )

    ingest >> raw_to_processed >> processed_to_curated >> register_catalog >> build_redshift_plan
