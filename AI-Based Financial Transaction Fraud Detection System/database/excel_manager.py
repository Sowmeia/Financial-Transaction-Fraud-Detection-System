"""Single-writer Excel persistence with lock file and atomic replacement."""
import os, shutil, tempfile, threading, time
from pathlib import Path
from contextlib import contextmanager
import pandas as pd
from openpyxl import load_workbook
from config import DB_PATH, BACKUPS

SHEETS = {
    "Users": ["User_ID", "Username", "Email", "Password_Hash", "Role", "Created_At", "Account_Status"],
    "Transactions": ["Transaction_ID", "Dataset_ID", "Transaction_Amount", "Transaction_Type", "Transaction_Date", "Actual_Label", "Predicted_Label", "Prediction_Probability", "Risk_Score", "Risk_Category", "Created_At"],
    "Fraud_Alerts": ["Alert_ID", "Transaction_ID", "Alert_Level", "Alert_Status", "Reviewed_By", "Created_At", "Reviewed_At"],
    "Model_Performance": ["Model_ID", "Model_Name", "Accuracy", "Precision", "Recall", "F1_Score", "ROC_AUC", "PR_AUC", "Trained_At"],
    "Datasets": ["Dataset_ID", "Dataset_Name", "File_Type", "Total_Records", "Total_Columns", "Uploaded_By", "Uploaded_At"],
    "Activity_Logs": ["Log_ID", "User_ID", "Action", "Description", "Created_At"],
    "Settings": ["Setting_ID", "Setting_Name", "Setting_Value", "Updated_At"],
}
_lock = threading.RLock()

@contextmanager
def workbook_lock():
    from filelock import FileLock, Timeout
    lock = FileLock(str(DB_PATH) + ".lock", timeout=30)
    with lock:
        yield

def initialize():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with workbook_lock():
        if not DB_PATH.exists():
            with pd.ExcelWriter(DB_PATH, engine="openpyxl") as writer:
                for name, cols in SHEETS.items(): pd.DataFrame(columns=cols).to_excel(writer, sheet_name=name, index=False)
        else:
            book = load_workbook(DB_PATH)
            changed = False
            for name, cols in SHEETS.items():
                if name not in book.sheetnames:
                    ws = book.create_sheet(name); ws.append(cols); changed = True
            if changed: book.save(DB_PATH)

def read(sheet):
    initialize()
    with workbook_lock():
        return pd.read_excel(DB_PATH, sheet_name=sheet, dtype=object).reindex(columns=SHEETS[sheet])

def append(sheet, records, unique_key=None):
    if not records: return
    initialize()
    with workbook_lock():
        frames = {name: pd.read_excel(DB_PATH, sheet_name=name, dtype=object) for name in SHEETS}
        old = frames[sheet].reindex(columns=SHEETS[sheet])
        new = pd.DataFrame(records).reindex(columns=SHEETS[sheet])
        if unique_key and unique_key in old:
            seen = set(old[unique_key].dropna().astype(str))
            new = new[~new[unique_key].astype(str).isin(seen)]
        if new.empty: return
        frames[sheet] = pd.concat([old, new], ignore_index=True)
        _atomic_save(frames)

def update(sheet, key, value, updates):
    initialize()
    with workbook_lock():
        frames = {name: pd.read_excel(DB_PATH, sheet_name=name, dtype=object) for name in SHEETS}
        df = frames[sheet]
        for col, val in updates.items():
            if col in df.columns: df.loc[df[key].astype(str) == str(value), col] = val
        _atomic_save(frames)

def _atomic_save(frames):
    BACKUPS.mkdir(exist_ok=True)
    try:
        stamp = time.strftime("%Y%m%d_%H%M%S")
        shutil.copy2(DB_PATH, BACKUPS / f"database_{stamp}.xlsx")
    except Exception: pass
    fd, temp = tempfile.mkstemp(suffix=".xlsx", dir=DB_PATH.parent); os.close(fd)
    try:
        with pd.ExcelWriter(temp, engine="openpyxl") as writer:
            for name, cols in SHEETS.items(): frames[name].reindex(columns=cols).to_excel(writer, sheet_name=name, index=False)
        os.replace(temp, DB_PATH)
    finally:
        if os.path.exists(temp): os.unlink(temp)
