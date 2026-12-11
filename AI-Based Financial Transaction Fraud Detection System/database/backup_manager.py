import shutil, time
from config import DB_PATH, BACKUPS

def backup():
    if not DB_PATH.exists(): return None
    target = BACKUPS / f"manual_backup_{time.strftime('%Y%m%d_%H%M%S')}.xlsx"
    shutil.copy2(DB_PATH, target)
    return target

def restore(path):
    path = str(path)
    if not DB_PATH.exists() or not path.lower().endswith('.xlsx'): raise ValueError('Invalid backup.')
    shutil.copy2(path, DB_PATH)
