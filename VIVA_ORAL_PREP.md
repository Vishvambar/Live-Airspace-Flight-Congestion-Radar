# 🎓 DEVL Oral & Viva Preparation Guide (`airspace-radar`)

**Exam Split:** 50% Mini-Project (`airspace-radar`) + 50% Lab Practicals (1–10)

---

## Part A (50%): Mini-Project (`airspace-radar`)

### 1. 30-Second Project Pitch
> *"A Medallion Data Engineering pipeline (**Bronze → Silver → Gold**) for live Indian Airspace ADS-B telemetry (`6.0°N–37.0°N, 68.0°E–97.5°E`) from the OpenSky Network API, backed by **DuckDB + Apache Parquet**, and visualized in a dark-mode **Streamlit + Plotly** War Room with **Live Ingest** and offline **Historical Replay**."*

### 2. Medallion Architecture Breakdown
- **Bronze (`src/ingest.py`):**
  - Calls `GET https://opensky-network.org/api/states/all?extended=1` (`timeout=15`).
  - Maps 18 positional fields (`icao24`, `callsign`, `origin_country`, `time_position`, `last_contact`, `longitude`, `latitude`, `baro_altitude`, `on_ground`, `velocity`, `true_track`, `vertical_rate`, `sensors`, `geo_altitude`, `squawk`, `spi`, `position_source`, `category`).
  - Stamps `snapshot_time` & `ingested_at_utc`.
  - Saves immutable `data/bronze/states_<snapshot_time>.parquet` + appends to `bronze_states` in `data/airspace.duckdb`. **Zero cleaning in Bronze.**
- **Silver (`src/transform_silver.py`):**
  - Transforms `bronze_states` → `silver_flights` inside DuckDB SQL:
    - Callsigns: `COALESCE(NULLIF(TRIM(callsign), ''), 'UNKNOWN')`
    - Null GPS filter: `WHERE latitude IS NOT NULL AND longitude IS NOT NULL`
    - Idempotent dedup: `QUALIFY ROW_NUMBER() OVER (PARTITION BY icao24, snapshot_time ORDER BY last_contact DESC) = 1`
    - Aviation units: `baro_altitude * 3.28084` (`altitude_ft`), `velocity * 1.94384` (`speed_knots`), `vertical_rate * 196.85` (`vertical_rate_fpm`)
    - Feature engineering: `flight_phase` (`ON_GROUND`, `CLIMBING` > 2.5 m/s, `DESCENDING` < -2.5 m/s, `CRUISING`) & `0.1°` spatial grids (`grid_lat`, `grid_lon`).
  - **DQ Audit (`dq_audit_log`):** Logs `run_timestamp`, `snapshot_time`, `raw_row_count`, `null_geo_dropped`, `duplicates_removed`, `silver_row_count`, `pass_rate_pct`.
- **Gold (`src/transform_gold.py`):**
  - `gold_airspace_congestion`: `0.1°` grid aggregation; flags `aircraft_count >= 5` as `CONGESTION_HOTSPOT` (**2.07 ms**).
  - `gold_country_summary`: Fleet & phase counts by `origin_country` (**2.00 ms**).
  - `gold_flight_anomalies`: Flags Squawk `7500/7600/7700`, `ABS(vertical_rate_fpm) > 3000`, and Low & Fast (`NOT on_ground AND altitude_ft < 10000 AND speed_knots > 280`) (**2.54 ms**).

### 3. Verified Metrics & Offline Survival
- **Banked Data:** 35 Parquet snapshots, **8,770 Bronze & Silver rows**, **0 null GPS coordinates**, **100.0% pass rate**, **34 congestion hotspots**, **399 anomalies** across snapshots.
- **Offline Demo:** `src/run_pipeline.py --bank 25` banks snapshots locally; `app.py` **Historical Replay** slider queries DuckDB offline with zero internet.

---

## Part B (50%): The 10 DEVL Lab Practicals

| # | Lab Topic | Key Concepts & Code | Connection to `airspace-radar` |
| :-: | :--- | :--- | :--- |
| **1** | **Data Ingestion & Pipeline** | Batch vs. streaming, timeouts, schema mapping, incremental append. | `src/ingest.py` + `src/run_pipeline.py` (`--once`, `--loop`, `--bank`). |
| **2** | **Data Quality & Python Viz** | Completeness (nulls), Uniqueness (dups), Validity; `pandas`, `plotly`. | `dq_audit_log` + Tab 3 charts in `app.py` (raw vs. silver, drop bars). |
| **3** | **API Design & Integration** | REST `GET`, query params, HTTP `200`/`429`, `.env` secrets. | OpenSky `/api/states/all` with `lamin/lamax/lomin/lomax` & `.env` auth. |
| **4** | **ETL Pipeline Extraction** | **ETL** (transform before load) vs. **ELT** (load raw first, SQL transform). | Uses **ELT**: raw Parquet/DuckDB first, SQL transforms in DuckDB. |
| **5–7** | **PostgreSQL Sink & Pipeline** | `psycopg2` / `SQLAlchemy`, `COPY`, `ON CONFLICT DO UPDATE` upsert. | Postgres = row-oriented **OLTP**; DuckDB = columnar **OLAP** (< 3 ms). Can sink Gold alerts to Postgres. |
| **8–9** | **PyMongo & MongoDB** | Document store (BSON), `insert_many()`, `find()`, `$group` aggregation. | Ideal for landing raw nested OpenSky JSON before flattening to Silver. |
| **10** | **PySpark Preprocessing** | Lazy DAG, distributed partitions, `Window.partitionBy()`, `na.drop()`. | DuckDB SQL (`ROW_NUMBER()`, unit math) ports 1-to-1 to PySpark for TB scale. |

---

## Part C: Top 4 Cross-Topic Viva Questions

1. **DuckDB vs. PostgreSQL vs. MongoDB vs. PySpark?**
   - **MongoDB:** Schema-less/nested JSON documents.
   - **PostgreSQL:** Transactional OLTP apps & concurrent row writes.
   - **DuckDB:** Single-node, zero-server columnar OLAP over Parquet (< 3 ms).
   - **PySpark:** Multi-node distributed ETL when data exceeds single-machine RAM.
2. **Why Parquet instead of CSV in Bronze?**
   - Columnar, compressed, schema-typed; DuckDB reads only queried columns (projection pushdown).
3. **Why `3.28084`, `1.94384`, and `196.85`?**
   - Converts OpenSky SI units to aviation standards: meters → feet, m/s → knots, m/s → feet/min.
4. **What are emergency squawk codes?**
   - `7500` = Hijack, `7600` = Radio failure, `7700` = General emergency.

