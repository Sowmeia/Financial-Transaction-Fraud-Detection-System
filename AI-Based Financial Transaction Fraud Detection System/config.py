from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
UPLOADS = DATA / "uploads"
PROCESSED = DATA / "processed"
REPORTS = ROOT / "reports"
BACKUPS = ROOT / "backups"
MODELS = ROOT / "models"
DB_PATH = DATA / "financial_fraud_database.xlsx"
MODEL_PATH = MODELS / "trained_model.joblib"
for directory in (DATA, UPLOADS, PROCESSED, REPORTS / "excel", REPORTS / "pdf", BACKUPS, MODELS):
    directory.mkdir(parents=True, exist_ok=True)

MAX_UPLOAD_MB = 100
APP_TITLE = "Sentinel | Fraud Intelligence"
