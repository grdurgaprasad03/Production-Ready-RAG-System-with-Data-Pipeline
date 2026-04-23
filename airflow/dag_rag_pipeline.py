from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests

# -----------------------------
# Config
# -----------------------------
API_URL = "http://localhost:8000/ingest"
DATA_FOLDER = "/path/to/pdf_folder"

# -----------------------------
# Task Function
# -----------------------------
def trigger_ingestion():
    response = requests.post(
        API_URL,
        json={"folder_path": DATA_FOLDER}
    )
    print(response.json())

# -----------------------------
# DAG Definition
# -----------------------------
default_args = {
    "owner": "durgaprasad",
    "start_date": datetime(2024, 1, 1),
    "retries": 1,
}

dag = DAG(
    "rag_ingestion_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    catchup=False
)

ingest_task = PythonOperator(
    task_id="trigger_rag_ingestion",
    python_callable=trigger_ingestion,
    dag=dag
)

ingest_task