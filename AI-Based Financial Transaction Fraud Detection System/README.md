# AI-Based Financial Transaction Fraud Detection System

A Streamlit demonstration app for exploring transaction datasets, training fraud models, scoring transactions, and reviewing alerts. Microsoft Excel (`data/financial_fraud_database.xlsx`) is the only permanent application database. Uploaded source files, model artifacts, reports, and backups are kept in separate local folders.

## Windows setup

```powershell
cd "C:\NEW PROJECTS\AI-Based Financial Transaction Fraud Detection System"
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (usually `http://localhost:8501`). On first run, use **Create account** to create the administrator; the first registered account receives the Admin role. Use a unique password of at least 12 characters. There are no hard-coded credentials.

## First demonstration

1. Sign in as the initial administrator.
2. Open **Dataset Upload** and choose **Generate synthetic demo data**. These records are explicitly marked synthetic test data.
3. Open **Model Training**, keep `Is_Fraud` as the target, choose an algorithm, and train.
4. Open **Fraud Detection** to score a single transaction or upload a bulk file.
5. Review alerts and transaction history, then generate Excel/PDF reports.

Credit card data such as `Time`, `Amount`, `V1`–`V28`, and `Class`, plus customized fields such as `Transaction_Amount` and `Is_Fraud`, are supported through column detection and flexible model features.

## Storage and operational notes

- Excel workbook: `data/financial_fraud_database.xlsx` with Users, Transactions, Fraud_Alerts, Model_Performance, Datasets, Activity_Logs, and Settings worksheets.
- Workbook writes use a shared file lock, an automatic pre-write backup, and a temporary workbook followed by atomic replacement. Avoid opening the workbook in Excel during app writes.
- This is a small academic demonstration. Excel is not an enterprise multi-writer database; run one app writer at a time.
- Passwords are stored as salted bcrypt hashes. Initial account creation is open until the first account exists; keep the app on a trusted machine/network.
- Risk is a separate 0–100 score; model probability and risk score are not proof of fraud. Alerts support review and do not block transactions.
- Supervised classification includes a stratified train/test split. SMOTE is intentionally not applied to the full dataset. An unlabeled dataset uses Isolation Forest, whose scores are anomaly indications, not confirmed labels.
- The current implementation supports Logistic Regression, Decision Tree, Random Forest, and Isolation Forest. XGBoost, cross-validation, and richer PDF charting are not included.

## Project structure

```text
app.py
config.py
database/                 Excel workbook persistence and backup
machine_learning/         training and prediction
utils/                    authentication
data/uploads/             source datasets
data/processed/           cleaned files
models/                   saved estimator
reports/excel/ reports/pdf/
backups/                  workbook backups
requirements.txt
```

The main application is routed through the sidebar in `app.py` so all workflows share the same session and persistence layer.
