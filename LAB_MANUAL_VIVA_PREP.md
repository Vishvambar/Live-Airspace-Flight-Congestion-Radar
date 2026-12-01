# 📘 DEVL Lab Manual (Experiments 1–10) & Brief Project Prep

---

## 🚀 Part 1: Mini-Project in Brief (`airspace-radar`)

- **Title:** Live Airspace Telemetry & Flight Congestion Radar
- **What it does:** Pulls live aircraft ADS-B telemetry over Indian Airspace (`6.0°N–37.0°N, 68.0°E–97.5°E`) from the OpenSky Network REST API (`/api/states/all`), processes it through a **Medallion Architecture (Bronze → Silver → Gold)** in **DuckDB + Parquet**, and visualizes it in a dark-mode **Streamlit + Plotly** dashboard.
- **3 Layers:**
  1. **Bronze (`src/ingest.py`):** Saves raw immutable Parquet (`data/bronze/states_<time>.parquet`) + appends to `bronze_states`.
  2. **Silver (`src/transform_silver.py`):** Cleans callsigns (`UNKNOWN`), drops null GPS, deduplicates via `QUALIFY ROW_NUMBER() OVER (PARTITION BY icao24, snapshot_time ORDER BY last_contact DESC) = 1`, converts units (`ft`, `knots`, `fpm`), classifies `flight_phase`, and logs metrics to `dq_audit_log`.
  3. **Gold (`src/transform_gold.py`):** Builds `gold_airspace_congestion` (hotspots `>= 5` aircraft), `gold_country_summary`, and `gold_flight_anomalies` (Squawk `7500/7600/7700`, `>3000 fpm`, Low & Fast `<10k ft & >280 kts`).
- **Key Numbers:** **35 banked snapshots** (offline Historical Replay ready), **8,770 rows**, **0 null GPS in Silver**, **100% pass rate**, **< 3 ms** Gold query latency.

---

## 🧪 Part 2: Lab Manual Viva Questions & Crisp Answers (Exp 1–10)

### Experiment 1: Data Ingestion (Multiple CSV Files)
1. **Data Engineering:** Designing systems to collect, ingest, clean, transform, and store data for analytics.
2. **Data Ingestion:** Importing raw data from sources (CSVs, APIs, DBs, IoT) into a storage system.
3. **Batch vs. Streaming:** Batch = periodic/scheduled (daily reports, low cost); Streaming = continuous real-time (fraud, live radar, IoT).
4. **Data Pipeline:** Automated sequence of steps moving data from source → processing → destination.
5. **Pandas:** Python library for tabular DataFrames (`read_csv()`, `to_csv()`, `concat()`, `describe()`).
6. **`merge()` vs. `concat()`:** `merge()` joins tables horizontally on a key column (SQL JOIN); `concat()` stacks DataFrames vertically/horizontally (`axis=0/1`).
7. **Why data validation?** Catches missing values, duplicates, schema mismatches, and empty files before corrupting downstream analytics.
8. **`ignore_index=True`:** Resets row indices (`0, 1, 2...`) after `concat()` instead of keeping duplicate original indices.
9. **Write CSV function:** `df.to_csv("output.csv", index=False)`.
10. **4 Applications:** Banking, Healthcare, E-commerce/Retail, IoT/Aviation.

### Experiment 2: Data Quality Assessment & Visualization
1. **Data Quality & Significance:** Fitness of data (completeness, consistency, accuracy, validity, uniqueness) so decisions and ML models aren't biased or broken.
2. **High-quality data traits:** Complete, unique, consistent, valid, accurate, timely.
3. **Handling missing values in Pandas:** `isnull()` to detect; `dropna()` to remove; `fillna()` with mean/median/mode/ffill/bfill.
4. **`fillna()` vs. `dropna()`:** `fillna()` replaces nulls with a value; `dropna()` deletes rows/columns containing nulls.
5. **`drop_duplicates()`:** Removes repeated rows to prevent inflated metrics and wasted storage.
6. **Role of transformation in ETL:** Standardizes formats/units (e.g., DOB → Age, meters → km/feet, `.str.upper().str.strip()`).
7. **Why box plots for outliers?** Visibly displays median, IQR (Q1–Q3), and points beyond `1.5 × IQR`.
8. **Matplotlib vs. Seaborn:** Matplotlib is low-level/customizable; Seaborn is built on Matplotlib for high-level statistical plots (heatmaps, boxplots) with cleaner defaults.
9. **Inconsistent format impact:** `"Mumbai"`, `"mumbai"`, `"MUMBAI"` get counted as 3 separate cities in `GROUP BY`.
10. **Advantage of visualizing DQ:** Instantly exposes null spikes, outliers, and drop rates (like Tab 3 in `airspace-radar`).

### Experiment 3: API Data Integration & Visualization
1. **Why integrate API + CSV?** Combines historical CSV records with live real-time data (weather, flights, stocks).
2. **Data merging:** Combining two datasets using a common key (`pd.merge(df1, df2, on="city")`).
3. **Join vs. Merge:** `df.join()` joins primarily on index; `pd.merge()` joins on explicit columns (`inner`, `left`, `right`, `outer`).
4. **Merge key:** Shared identifier column (e.g., `City` or `icao24`).
5. **If keys mismatch:** Inner merge drops rows; left/outer merge produces `NaN`s for unmatched records.
6. **Why visualization?** Turns raw rows into instant patterns, trends, and anomalies.
7. **Line vs. Bar chart:** Line = continuous trends over time; Bar = categorical comparisons.
8. **When to use Scatter Plot?** Relationship/correlation between two numerical variables (e.g., Altitude vs. Speed).
9. **Dashboard:** Interactive UI combining KPIs, charts, and filters (e.g., Streamlit + Plotly).
10. **Libraries used:** `requests`, `pandas`, `matplotlib`, `plotly`.

### Experiment 4: Building an ETL Pipeline
1. **ETL stages:** **Extract** (read CSV/API/JSON) → **Transform** (clean, dedup, standardize, feature engineer) → **Load** (write to CSV/SQL/PostgreSQL/Parquet).
2. **Why ETL?** Automates repeatable, auditable data prep instead of manual one-off scripts.
3. **Transformations performed:** Null handling, deduplication, type casting, column standardization, merging on key.
4. **Why logging?** Tracks row counts, timestamps, warnings, and failures for debugging/auditing (like `dq_audit_log`).
5. **Why `'City'` key?** Acts as the common foreign/join key linking historical CSV records with live weather API data.
6. **ETL pipeline vs. normal Python script:** A pipeline is modular (E-T-L), logged, repeatable, idempotent, and fault-tolerant.
7. **Connection to other experiments:** Uses cleaned data from Exp 2 + API integration from Exp 3, and prepares the pipeline for PostgreSQL loading in Exp 5 & 7.

### Experiment 5: PostgreSQL Installation & Loading into Sink
1. **Role of `psycopg2`:** Python DB-API 2.0 driver that opens connections, executes SQL, and transfers data to PostgreSQL.
2. **Why `conn.commit()`?** PostgreSQL wraps writes in transactions; without `commit()`, inserts are rolled back when the connection closes.
3. **Why `execute_values()`?** Batches many rows into a single multi-row `INSERT` statement—orders of magnitude faster than row-by-row `execute()`.
4. **Securing credentials:** Store `DB_HOST`, `DB_USER`, `DB_PASSWORD` in `.env` (`python-dotenv`) or environment variables—never hardcode in `.py` files.

### Experiment 6: Employee Management System (PostgreSQL CRUD)
1. **Relational database:** Stores structured data in tables (rows/columns) linked by keys.
2. **PostgreSQL:** Open-source, ACID-compliant object-relational DBMS.
3. **DB connectivity:** Using a driver (`psycopg2` / `SQLAlchemy`) to send SQL from Python to the DB server.
4. **CRUD:** **C**reate (`INSERT`), **R**ead (`SELECT`), **U**pdate (`UPDATE`), **D**elete (`DELETE`).
5. **Primary Key vs. Foreign Key:** PK uniquely identifies a row in its own table (`NOT NULL`, `UNIQUE`); FK references a PK in another table to enforce referential integrity.
6. **Why separate tables (Department, Role, Employee)?** Normalization—eliminates data redundancy and update anomalies.
7. **`fetchone()` vs. `fetchall()`:** `fetchone()` returns 1 row (tuple) or `None`; `fetchall()` returns a list of all remaining rows.

### Experiment 7: Data Pipeline for PostgreSQL (`SQLAlchemy`)
1. **Why `SQLAlchemy` `create_engine` over raw `psycopg2`?** Provides high-level ORM/DataFrame integration (`df.to_sql()`), dialect abstraction, and built-in **connection pooling**.
2. **`if_exists="replace"` vs. alternatives:** `"replace"` drops & recreates the table; `"append"` adds rows to existing table; `"fail"` raises an error if table exists.
3. **Why median instead of mean for salary?** Median is robust against extreme outliers (e.g., one `980000` salary skews the mean, not the median).
4. **DB vs. Flat File (CSV):** DB gives ACID transactions, indexing, concurrent access, and constraints; CSV has no concurrency or schema enforcement.
5. **What if pipeline runs twice?** With `if_exists="replace"`, data is overwritten; with `"append"`, rows duplicate unless you use upsert (`ON CONFLICT DO UPDATE`) or window dedup.
6. **Scheduling:** `cron` job (Linux), Task Scheduler, Python `schedule` loop, or Apache Airflow.

### Experiment 8: PyMongo Core Operations
1. **SQL vs. NoSQL (MongoDB):** SQL = rigid schema, tables/rows, ACID joins; MongoDB = flexible schema, JSON-like BSON documents, horizontal scaling.
2. **Document & Collection:** Document = single JSON-like key-value record (row); Collection = group of documents (table).
3. **`insert_one()` vs. `insert_many()`:** Inserts 1 dict vs. a list of dicts.
4. **`_id` field:** Auto-generated unique 12-byte `ObjectId` primary key for every document.
5. **`update_one()`/`update_many()` vs. `replace_one()`:** `update_*` modifies specific fields (`$set`, `$inc`); `replace_one()` overwrites the entire document (preserving `_id`).
6. **`$gt` operator:** "Greater than" query filter (e.g., `{"cgpa": {"$gt": 8.0}}`).
7. **Aggregation pipeline (`$match`, `$group`, `$sort`):** `$match` filters docs (`WHERE`), `$group` aggregates (`GROUP BY` with `$avg`/`$sum`), `$sort` orders output (`ORDER BY`).
8. **`delete_one()` vs. `delete_many()`:** Deletes first matching document vs. all matching documents.
9. **When MongoDB > PostgreSQL?** Rapidly changing schemas, nested arrays/objects, unstructured/semi-structured JSON logs.

### Experiment 9: Hospital Management System (Python + MongoDB)
- **Key modeling concept:** **Embedded** (nesting contact/prescriptions inside a Patient doc for fast single reads) vs. **Referenced** (linking `doctor_id` / `patient_id` across `doctors`, `patients`, `appointments` collections).
- **Local connection URI:** `MongoClient("mongodb://localhost:27017/")`.
- **Why MongoDB for HMS?** Medical reports vary per patient (different tests, prescriptions, allergies), so flexible BSON documents avoid frequent `ALTER TABLE` migrations.

### Experiment 10: Data Preprocessing using PySpark
1. **Apache Spark & PySpark:** Distributed in-memory computing engine for big data (GBs–TBs); PySpark is its Python API.
2. **`SparkSession`:** Unified entry point to Spark (`SparkSession.builder.master("local[*]").getOrCreate()`).
3. **PySpark DataFrame:** Distributed collection of schema-typed rows/columns built on RDDs.
4. **Lazy Evaluation (Transformations vs. Actions):** Transformations (`select`, `filter`, `withColumn`, `fillna`) only build a DAG execution plan; Actions (`show()`, `collect()`, `count()`) trigger actual computation.
5. **Handling nulls in PySpark:** `df.fillna({"price": avg_price, "stock_quantity": 0})` or `df.na.drop()`.
6. **`withColumn()` & `when()`:** `withColumn("inventory_value", col("price") * col("stock_quantity"))` creates derived features; `when(col("stock_quantity") <= 5, "Immediate Action Required")` applies conditional logic.
7. **`spark.stop()`:** Gracefully shuts down the `SparkSession` and releases cluster/JVM memory resources.

