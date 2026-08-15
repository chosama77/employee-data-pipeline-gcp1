# employee-data-pipeline-gcp1
Employee ETL Project (Airflow)

# 🚀 Enterprise Employee Data Pipeline on GCP

An end-to-end automated Cloud ETL Pipeline built on **Google Cloud Platform (GCP)**. This project extracts employee and organizational data, stores raw files in Google Cloud Storage, transforms and cleanses the records via Google Cloud Data Fusion, loads structured data into Google BigQuery, and serves interactive business analytics through Looker Studio.

---

## 🏗️ Architecture Diagram

![GCP ETL Architecture](ETL%20Archietecture%20Diagram.png)

---

## 🔄 End-to-End Data Workflow

1. **Extraction & Loading (Python):** 
   Python scripts (`Employees_Data.py`) extract raw data payloads and programmatically upload them into a landing bucket in **Google Cloud Storage (GCS)**.
   
2. **Data Transformation (Cloud Data Fusion & Wrangler):** 
   **Cloud Data Fusion** reads raw CSV files from GCS. Using visual ETL and Wrangler directives, field types are normalized, missing records are cleaned, and data transformation rules are applied.

3. **Data Warehousing (Google BigQuery):** 
   Transformed, high-quality data is written directly into structured **BigQuery** tables for analytical querying and long-term storage.

4. **Orchestration & Workflow Scheduling (Apache Airflow):** 
   Automated DAGs (`Dag.py`) schedule and monitor execution runs to ensure reliability and pipeline consistency.

5. **Business Intelligence (Looker Studio):** 
   An interactive **Looker Studio** dashboard connects live to BigQuery to visualize key metrics, department performance, and employee reports.

---

## 🛠️ Tech Stack & GCP Services

* **Language:** Python
* **Data Lake / Storage:** Google Cloud Storage (GCS)
* **ETL & Data Cleaning:** Google Cloud Data Fusion & Wrangler
* **Data Warehouse:** Google BigQuery
* **Orchestration:** Apache Airflow
* **Visualization & BI:** Looker Studio

---

## 📂 Repository Structure

```text
Employee-Data-Pipeline GCP 1/
│
├── ET L Archietecture Diagram.png       # Architecture diagram
│
├── Python Scripts & DAGs/
│   ├── Employees_Data.py                # Data generation/extraction script
│   ├── Dag.py                           # Main Airflow DAG for pipeline execution
│   			                 # Secondary orchestration DAG script
│
├── Visual Proof & Screenshots/
│   ├── Cloud Storage Bucket.png         # GCS Landing zone confirmation
│   ├── Data Fusion Pipeline.png         # Data Fusion pipeline workflow UI
│   ├── Data Fusion Transformation.PNG   # Visual transformation & Wrangler steps
│   ├── BigQuery Table.png               # Structured table query output in BigQuery
│   ├── flow Instance.png                # Pipeline run instance execution logs
│   ├── Employee Report Looker Studio.png# Interactive dashboard UI screenshot
│   └── Looker Studio.pdf                # Full exported BI report PDF
│
└── Employee_Data_Pipeline.docx          # Original project requirements document
