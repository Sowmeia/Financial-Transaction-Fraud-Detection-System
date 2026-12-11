import uuid, bcrypt
from datetime import datetime, timezone
from database import excel_manager as db

def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def hash_password(password): return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
def verify_password(password, stored):
    try: return bcrypt.checkpw(password.encode(), str(stored).encode())
    except Exception: return False
def register(username, email, password, role="User"):
    users = db.read("Users")
    if users.Username.astype(str).str.casefold().eq(username.casefold()).any(): raise ValueError("That username is already registered.")
    if users.Email.astype(str).str.casefold().eq(email.casefold()).any(): raise ValueError("That email is already registered.")
    user = {"User_ID": str(uuid.uuid4()), "Username": username.strip(), "Email": email.strip(), "Password_Hash": hash_password(password), "Role": role, "Created_At": now(), "Account_Status": "Active"}
    db.append("Users", [user], "User_ID")
    log(user["User_ID"], "REGISTER", f"Created {role} account")
    return {k:v for k,v in user.items() if k != "Password_Hash"}
def login(username, password):
    users = db.read("Users")
    rows = users[users.Username.astype(str).str.casefold() == username.casefold()]
    if rows.empty: return None
    row = rows.iloc[0]
    if row.Account_Status != "Active" or not verify_password(password, row.Password_Hash): return None
    user = {k:row[k] for k in ("User_ID", "Username", "Email", "Role")}
    log(user["User_ID"], "LOGIN", "Successful login")
    return user
def log(user_id, action, description):
    import uuid
    db.append("Activity_Logs", [{"Log_ID":str(uuid.uuid4()),"User_ID":user_id,"Action":action,"Description":description,"Created_At":now()}], "Log_ID")
