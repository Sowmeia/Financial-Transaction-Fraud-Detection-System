import uuid
from datetime import datetime, timezone
import joblib, numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, average_precision_score
from config import MODEL_PATH
from utils.authentication import now
from database import excel_manager as db

TARGET_NAMES = ["Class", "is_fraud", "Is_Fraud", "fraud", "Fraud", "label", "Actual_Label"]
DROP_NAMES = {"Transaction_ID", "transaction_id", "id", "ID", "Predicted_Label", "Risk_Score"}

def find_target(df):
    return next((c for c in TARGET_NAMES if c in df.columns), None)

def train(df, model_name="Random Forest", target=None):
    target = target or find_target(df)
    if not target: return train_anomaly(df)
    clean = df.dropna(subset=[target]).copy()
    y = clean[target]
    if y.dtype == object:
        vals = y.astype(str).str.strip().str.lower()
        y = vals.map({"fraud":1,"true":1,"yes":1,"1":1,"legitimate":0,"false":0,"no":0,"0":0}).fillna(pd.to_numeric(vals,errors="coerce"))
    y = pd.to_numeric(y, errors="coerce").fillna(0).astype(int)
    if y.nunique() < 2: raise ValueError("The chosen label needs both fraud and legitimate examples.")
    X = clean.drop(columns=[target] + [c for c in DROP_NAMES if c in clean.columns], errors="ignore")
    X = X.drop(columns=[c for c in TARGET_NAMES if c in X.columns], errors="ignore")
    if X.empty: raise ValueError("No usable input features found.")
    numeric = X.select_dtypes(include=np.number).columns.tolist(); categorical = [c for c in X.columns if c not in numeric]
    prep = ColumnTransformer([("num",Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]),numeric),
                             ("cat",Pipeline([("impute",SimpleImputer(strategy="most_frequent")),("encode",OneHotEncoder(handle_unknown="ignore", max_categories=40))]),categorical)], remainder="drop")
    models = {"Logistic Regression":LogisticRegression(max_iter=1200,class_weight="balanced"),"Decision Tree":DecisionTreeClassifier(max_depth=12,class_weight="balanced",random_state=42),"Random Forest":RandomForestClassifier(n_estimators=140,min_samples_leaf=2,class_weight="balanced_subsample",n_jobs=-1,random_state=42)}
    if model_name not in models: model_name="Random Forest"
    stratify = y if y.value_counts().min() >= 2 else None
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=stratify)
    pipe=Pipeline([("prep",prep),("model",models[model_name])]); pipe.fit(Xtr,ytr)
    prob=pipe.predict_proba(Xte)[:,1]; pred=(prob>=.5).astype(int)
    metrics={"Accuracy":accuracy_score(yte,pred),"Precision":precision_score(yte,pred,zero_division=0),"Recall":recall_score(yte,pred,zero_division=0),"F1_Score":f1_score(yte,pred,zero_division=0),"ROC_AUC":roc_auc_score(yte,prob) if len(set(yte))==2 else 0,"PR_AUC":average_precision_score(yte,prob)}
    bundle={"pipeline":pipe,"features":list(X.columns),"target":target,"anomaly":False,"model_name":model_name,"metrics":metrics}
    MODEL_PATH.parent.mkdir(exist_ok=True); joblib.dump(bundle,MODEL_PATH)
    db.append("Model_Performance",[{"Model_ID":str(uuid.uuid4()),"Model_Name":model_name,**metrics,"Trained_At":now()}],"Model_ID")
    return {"bundle":bundle,"metrics":metrics,"y_test":yte,"pred":pred,"prob":prob}

def train_anomaly(df):
    X=df.drop(columns=[c for c in DROP_NAMES|set(TARGET_NAMES) if c in df],errors="ignore").select_dtypes(include=np.number)
    if X.shape[1]==0: raise ValueError("Unlabeled anomaly detection requires numeric features.")
    pipe=Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler()),("model",IsolationForest(n_estimators=160,contamination="auto",random_state=42))]);pipe.fit(X)
    bundle={"pipeline":pipe,"features":list(X.columns),"target":None,"anomaly":True,"model_name":"Isolation Forest","metrics":{}}
    joblib.dump(bundle,MODEL_PATH)
    return {"bundle":bundle,"metrics":{},"y_test":None,"pred":None,"prob":None}
