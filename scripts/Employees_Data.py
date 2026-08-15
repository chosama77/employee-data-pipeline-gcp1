import random
import pandas as pd
from faker import Faker
from google.cloud import storage

def run_employee_pipeline():
    fake = Faker()

    departments = [
        "Engineering",
        "HR",
        "Finance",
        "Marketing",
        "Sales",
        "Operations",
        "Customer Support",
    ]

    job_titles = [
        "Software Engineer",
        "Data Analyst",
        "HR Manager",
        "Accountant",
        "Marketing Specialist",
        "Sales Executive",
        "Project Manager",
    ]

    def generate_employee(employee_id):
        return {
            "employee_id": employee_id,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "full_name": fake.name(),

            # PII (Synthetic/Fake)
            "email": fake.email(),
            "phone_number": fake.phone_number(),
            "mobile_number": fake.msisdn(),
            "date_of_birth": fake.date_of_birth(minimum_age=21, maximum_age=65),
            "home_address": fake.address().replace("\n", ", "),
            "city": fake.city(),
            "state": fake.state(),
            "postal_code": fake.postcode(),
            "country": fake.country(),

            # Identifier-like values
            "ssn": fake.ssn(),
            "passport_number": fake.bothify(text="??########"),
            "driver_license": fake.bothify(text="??-########"),
            "employee_badge": fake.bothify(text="EMP-#####"),

            # Employment
            "department": random.choice(departments),
            "job_title": random.choice(job_titles),
            "hire_date": fake.date_between(start_date="-10y", end_date="today"),
            "salary": random.randint(50000, 180000),
            "manager": fake.name(),
            "office_location": fake.city(),

            # Other
            "username": fake.user_name(),
            "company_email": fake.company_email(),
        }

    # 1. Generate 1000 fake employees
    print("Generating synthetic employee data...")
    employees = [generate_employee(i + 1001) for i in range(1000)]
    df = pd.DataFrame(employees)

    # 2. Save to local temporary directory (highly recommended for Airflow environments)
    csv_filename = "/tmp/employees.csv"
    df.to_csv(csv_filename, index=False)
    print(f"Saved {len(df)} records locally to '{csv_filename}'.")

    # 3. Upload to Google Cloud Storage
    try:
        client = storage.Client(project="etl-data-pipeline-502218")
        bucket = client.bucket("bkt_employeeetl1")
        blob = bucket.blob("datasets/employees.csv")

        print("Uploading file...")
        blob.upload_from_filename(csv_filename)
        print("Uploaded successfully to gs://bkt_employeeetl1/datasets/employees.csv")

    except Exception as e:
        print(f"\nAn error occurred during GCS upload: {e}")


