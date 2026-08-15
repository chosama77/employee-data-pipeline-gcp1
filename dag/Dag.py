# Save this file as: Dag.py (or employee_dag.py)
import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

# 1. Look for the file 'Employees_Data.py' and import its 'run_employee_pipeline' function
from scripts.Employees_Data import run_employee_pipeline

from airflow.providers.google.cloud.operators.datafusion import CloudDataFusionStartPipelineOperator

default_args = {
    "start_date": datetime.datetime(2026, 1, 1), 
    "retries": 1,
    "retry_delay": datetime.timedelta(minutes=5),
}

with DAG(
    dag_id="employeeetl-pipeline",
    default_args=default_args,
    schedule="@daily",      # Runs automatically once every day
    catchup=False,
    tags=["gcs", "csv", "etl"],
) as dag:

    upload_task = PythonOperator(
        task_id="extract_data",
        python_callable=run_employee_pipeline,  # 2. Points directly to our imported function
    )

    upload_task

    start_pipeline = CloudDataFusionStartPipelineOperator(
    location="us-central1",
    pipeline_name="employeeetl1_pipeline",
    instance_name="datafusion-dev",
    pipeline_timeout=1000,
    task_id="start_df_pipeline",
)

upload_task >> start_pipeline