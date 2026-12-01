# 🚀 Installation & Run Guide — Airspace Radar

Step-by-step guide to clone, set up, run the Medallion ETL pipeline, and launch the dark-mode **Airspace Radar** dashboard.

---

## 1. Prerequisites
- **Python 3.10+** (tested on Python 3.12 / 3.14)
- **Git**
- *(Optional)* An [OpenSky Network](https://opensky-network.org/) account for higher API rate limits.

---

## 2. Clone the Repository

```bash
git clone https://github.com/Vishvambar/Live-Airspace-Flight-Congestion-Radar.git
cd Live-Airspace-Flight-Congestion-Radar
```
*(If your repo folder is named `airspace-radar`, `cd airspace-radar`.)*

---

## 3. Create Virtual Environment & Install Dependencies

### Linux / macOS
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## 4. Configure OpenSky Credentials (Optional)
The pipeline works **anonymously** out of the box, or **100% offline** using the banked snapshots in `data/bronze/`.

To use your own OpenSky OAuth2 or Basic Auth credentials for higher live polling limits, create a `.env` file in the project root:

```env
OPENSKY_CLIENT_ID=your_client_id
OPENSKY_CLIENT_SECRET=your_client_secret
# Or Basic Auth:
OPENSKY_USERNAME=
OPENSKY_PASSWORD=
```

---

## 5. Run the Medallion Pipeline (`Bronze → Silver → Gold`)

### Option A: Single Live Pipeline Run
Fetches 1 live snapshot from OpenSky, cleans it in Silver, logs to `dq_audit_log`, and updates Gold marts:
```bash
python src/run_pipeline.py --once
```

### Option B: Bank Snapshots for Offline Demo
Collects/banks 25+ snapshots into `data/bronze/` and DuckDB so Historical Replay works without internet:
```bash
python src/run_pipeline.py --bank 25
```

### Option C: Continuous Polling Loop
Polls OpenSky every 60 seconds:
```bash
python src/run_pipeline.py --loop --interval 60
```

### Option D: Rebuild Silver & Gold from Existing Bronze Parquet Files
```bash
python src/run_pipeline.py --rebuild
```

---

## 6. Launch the Streamlit War Room Dashboard

```bash
streamlit run app.py
```

Open your browser at **`http://localhost:8501`**.

### Dashboard Modes
- **Historical Replay (Default):** Slide across all banked snapshots in `data/bronze/`—works **100% offline** with Wi-Fi turned off.
- **Live Ingest:** Click **"⚡ Fetch Live Telemetry Snapshot"** in the sidebar to trigger `run_pipeline.py` live and refresh all 3 tabs.
