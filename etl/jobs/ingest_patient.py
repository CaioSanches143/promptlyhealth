import sqlite3
import csv
from warnings import catch_warnings
from pathlib import Path

# Variables
DB_PATH = "sql/promptlyhealth.db"
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "../source/patient_data.csv"
LOAD_PATIENT = BASE_DIR/"../../sql/script/load_patient.sql"
TRANSFORM_PATIENT = BASE_DIR/"../../sql/script/transform_fhir_patient.sql"
TEST_PATH = BASE_DIR/"../../sql/test"
DDL_PATH = BASE_DIR/"../../sql/ddl"

# 0. Create SQL lite connection
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 1. Creating tables on SQLitle if is needed
print(f"------- [DONE] CREATING TABLES ON SQL  --------\n")

for file in DDL_PATH.iterdir():
    if file.is_file():
        with open(DDL_PATH/file.name, "r", encoding="utf-8") as f:
            sql = f.read()
        cursor.execute(sql)
        conn.commit()
        print (f"   table: {file.name} was created")



# 2. Reading from CSV

with open(CSV_PATH, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    rows = []
    for row in reader:
        rows.append((
            row.get("first_name"),
            row.get("last_name"),
            row.get("birth_date"),
            row.get("gender"),
            row.get("address"),
            row.get("city"),
            row.get("state"),
            row.get("zip_code"),
            row.get("phone_number"),
            row.get("email"),
            row.get("emergency_contact_name"),
            row.get("emergency_contact_phone"),
            row.get("blood_type"),
            row.get("insurance_provider"),
            row.get("insurance_number"),
            row.get("marital_status"),
            row.get("preferred_language"),
            row.get("nationality"),
            row.get("allergies"),
            row.get("last_visit_date"),
            row.get("created_at")
        ))


# 3. Insert data to patient table (full refresh)

cursor.execute("DELETE FROM patient")
conn.commit()

with open(LOAD_PATIENT, "r", encoding="utf-8") as f:
    sql = f.read()
cursor.executemany(sql, rows)
conn.commit()

print(f"\n------- [DONE] LOAD PATIENT  ----------------\n")


# 4. Insert data to fhir_patient table (full refresh)
cursor.execute("DELETE FROM fhir_patient")
conn.commit()

with open(TRANSFORM_PATIENT, "r", encoding="utf-8") as f:
    sql = f.read()
cursor.execute(sql)

print(f"------- [DONE] TRANSFORM FHIR_PATIENT  -------------\n")
conn.commit()


# 5. Tests

print(f"------- [DONE] TESTS  ----------------------")
for file in TEST_PATH.iterdir():
    if file.is_file():
        with open(TEST_PATH/file.name, "r", encoding="utf-8") as f:
            sql = f.read()
        cursor.execute(sql)
        results = cursor.fetchone()[0]
        if results > 1:
            print(f"    [ERROR]: {file.name} -> {results}")
        else:
            print(f"    [OK]: {file.name}")

# 5. Fechar conexão
conn.close()