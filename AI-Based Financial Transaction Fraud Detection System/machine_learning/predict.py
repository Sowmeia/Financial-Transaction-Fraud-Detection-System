import joblib, numpy as np, pandas as pd
from config import MODEL_PATH

def predict(df, bundle=None):
    b=bundle or joblib.load(MODEL_PATH)
    X=df.reindex(columns=b["features"])
    if b["anomaly"]:
        raw=b["pipeline"].decision_function(X); prob=1/(1+np.exp(raw*4)); label=(b["pipeline"].predict(X)==-1).astype(int)
    else:
        prob=b["pipeline"].predict_proba(X)[:,1]; label=(prob>=.5).astype(int)
    out=df.copy(); out["Predicted_Label"]=label; out["Prediction_Probability"]=prob
    out["Risk_Score"]=(prob*100).round().astype(int); out["Risk_Category"]=pd.cut(out.Risk_Score,[-1,30,60,100],labels=["Low","Medium","High"]).astype(str)
    out["Prediction_Basis"]="Model estimate; verify through review"
    return out
