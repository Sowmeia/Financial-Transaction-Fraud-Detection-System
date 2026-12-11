import io, uuid
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from config import APP_TITLE, UPLOADS, MODEL_PATH, MAX_UPLOAD_MB
from database import excel_manager as db
from utils.authentication import register, login, now, log
from machine_learning.train_model import train, find_target
from machine_learning.predict import predict

st.set_page_config(page_title=APP_TITLE,page_icon="S",layout="wide",initial_sidebar_state="expanded")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--canvas:#0b1118;--surface:#101923;--raised:#141f2b;--line:#263442;--ink:#edf3f7;--muted:#91a0ad;--accent:#73d6c2;--red:#e87979;--amber:#e8b86d;--green:#7bc9a3}
.stApp{background:var(--canvas);color:var(--ink);font-family:'DM Sans',sans-serif}
[data-testid="stHeader"],[data-testid="stToolbar"]{background:transparent!important}
[data-testid="stSidebar"]{background:#0d151d;border-right:1px solid var(--line)}
h1,h2,h3{font-family:'Manrope',sans-serif;letter-spacing:-.035em;color:var(--ink)}
.eyebrow{color:var(--accent);letter-spacing:.16em;text-transform:uppercase;font-size:.7rem;font-weight:700}
.hero{padding:22px 0 15px}.hero h1{font-size:2.3rem;line-height:1.1;margin:.35rem 0}.hero p{color:var(--muted);max-width:68ch;line-height:1.6}
[data-testid="stMetric"]{background:var(--surface);border:1px solid var(--line);padding:17px 20px;border-radius:10px;min-height:116px}
[data-testid="stMetricLabel"]{color:var(--muted);font-size:.78rem}[data-testid="stMetricValue"]{color:var(--ink);font-family:'DM Mono',monospace;font-size:1.75rem;font-variant-numeric:tabular-nums;white-space:nowrap}
[data-testid="stMetricDelta"]{font-size:.74rem}
div.stButton>button,div.stDownloadButton>button{border-radius:6px;border:1px solid #35554f;background:#18302e;color:#eafff8;font-weight:650;transition:.18s}
div.stButton>button:hover,div.stDownloadButton>button:hover{background:#23443f;border-color:var(--accent);transform:translateY(-1px)}
div.stButton>button:focus-visible,div.stDownloadButton>button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:9px;overflow:hidden}
[data-testid="stPlotlyChart"]{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:8px 10px}
[data-testid="stSelectbox"] label,[data-testid="stDateInput"] label{color:var(--muted);font-size:.8rem}
.section-kicker{font:600 .7rem 'DM Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.statusline{display:flex;align-items:center;gap:9px;color:#a4b3bd;font-size:.8rem;padding:9px 12px;border:1px solid var(--line);border-radius:7px;background:#0e171f}
.statusdot{width:7px;height:7px;border-radius:50%;background:var(--accent);display:inline-block}
.panelnote{color:var(--muted);font-size:.8rem;line-height:1.55}
footer{visibility:hidden}
@media(max-width:900px){.hero h1{font-size:1.9rem}[data-testid="stMetricValue"]{font-size:1.4rem}[data-testid="stMetric"]{padding:14px;min-height:100px}}
</style>""",unsafe_allow_html=True)
db.initialize()
for k,v in {"user":None,"dataset":None,"dataset_id":None,"trained":False}.items():
    if k not in st.session_state: st.session_state[k]=v

def page_header(kicker,title,desc=""):
    st.markdown(f'<div class="hero"><div class="eyebrow">{kicker}</div><h1>{title}</h1><p>{desc}</p></div>',unsafe_allow_html=True)

def polish_chart(fig, height=330):
    fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font={"family":"DM Sans, sans-serif","color":"#b7c4ce","size":12},title={"font":{"family":"Manrope, sans-serif","size":16,"color":"#edf3f7"},"x":0.02,"xanchor":"left"},legend={"bgcolor":"rgba(0,0,0,0)","orientation":"h","y":1.08,"x":0.02},margin={"l":22,"r":18,"t":70,"b":24},height=height)
    fig.update_xaxes(showgrid=False,zeroline=False,linecolor="#263442",tickfont={"color":"#91a0ad"})
    fig.update_yaxes(showgrid=True,gridcolor="rgba(145,160,173,.12)",zeroline=False,linecolor="#263442",tickfont={"color":"#91a0ad"})
    return fig

def synthetic_data(n=1200,seed=7):
    rng=np.random.default_rng(seed); fraud=rng.binomial(1,.065,n); amount=np.round(np.where(fraud,rng.lognormal(5.4,1,n),rng.lognormal(3.5,1,n)),2); hour=rng.integers(0,24,n); typ=rng.choice(["Card","Transfer","Cash","Online"],n,p=[.45,.28,.12,.15]); date=pd.Timestamp.now().normalize()-pd.to_timedelta(rng.integers(0,90,n),unit="D")+pd.to_timedelta(hour,unit="h")
    return pd.DataFrame({"Transaction_ID":[f"SYN-{i+1:06d}" for i in range(n)],"Transaction_Date":date,"Amount":amount,"Transaction_Type":typ,"Hour":hour,"Account_Age_Days":rng.integers(1,2400,n),"Is_Fraud":fraud})

def login_screen():
    page_header("SENTINEL FINANCIAL INTELLIGENCE","Fraud detection, with context.","A decision support workspace for transaction risk, model evaluation, and review workflows.")
    users=db.read("Users"); first=users.empty
    left,right=st.columns([1.15,.85],gap="large")
    with left:
        st.subheader("Secure access"); t1,t2=st.tabs(["Sign in","Create account"])
        with t1:
            with st.form("login"):
                username=st.text_input("Username"); password=st.text_input("Password",type="password"); go=st.form_submit_button("Sign in",use_container_width=True)
            if go:
                u=login(username,password)
                if u: st.session_state.user=u; st.rerun()
                else: st.error("Sign-in failed. Check your username and password.")
        with t2:
            if first: st.info("First run: create the administrator account. Choose a unique password and store it safely.")
            with st.form("register"):
                uname=st.text_input("Username",key="new_user"); email=st.text_input("Email",key="new_email"); pw=st.text_input("Password (12+ characters)",type="password",key="new_pw"); pw2=st.text_input("Confirm password",type="password",key="new_pw2"); create=st.form_submit_button("Create account",use_container_width=True)
            if create:
                if len(pw)<12: st.error("Use a password with at least 12 characters.")
                elif pw!=pw2: st.error("The passwords do not match.")
                elif "@" not in email: st.error("Enter a valid email address.")
                else:
                    try: register(uname,email,pw,"Admin" if first else "User"); st.success("Account created. Sign in to continue.")
                    except ValueError as e: st.error(str(e))
    with right:
        st.markdown("### Intelligence, not automation"); st.write("Score transactions, compare models and prioritize analyst review. A model result is an estimate, not a confirmed fraud finding.")
        st.markdown("**Privacy by design**  \nPasswords are salted and hashed. Excel is the only application database; uploaded files and models are stored separately.")
        st.caption("Academic demonstration · Local Excel single-writer storage")

if not st.session_state.user: login_screen(); st.stop()
user=st.session_state.user; is_admin=user.get("Role")=="Admin"
pages=["Dashboard","Dataset Upload","Preprocessing","Exploratory Analysis","Feature Engineering","Model Training","Fraud Detection","Fraud Alerts","Transaction History","Reports"]
if is_admin: pages += ["User Management","Settings"]
with st.sidebar:
    st.markdown("<div class='eyebrow'>SENTINEL / FRAUD INTELLIGENCE</div>",unsafe_allow_html=True); st.markdown(f"### {user['Username']}"); st.caption(user["Role"]+" workspace"); page=st.radio("WORKSPACE",pages,label_visibility="collapsed"); st.divider()
    if st.button("Log out",use_container_width=True): log(user["User_ID"],"LOGOUT","User signed out"); st.session_state.user=None; st.rerun()
    st.caption("Local Excel workbook storage")

def usable_dataset():
    if st.session_state.dataset is None: st.warning("Upload data or generate the synthetic demo dataset to get started."); return False
    return True
def transactions_df():
    df=db.read("Transactions")
    for c in ("Risk_Score","Transaction_Amount","Prediction_Probability"): df[c]=pd.to_numeric(df[c],errors="coerce")
    return df
def record_predictions(out,dataset_id,actual=None):
    rows=[]
    for _,r in out.iterrows():
        tid=str(r.get("Transaction_ID",r.get("transaction_id",f"TX-{uuid.uuid4().hex[:10]}"))); act=r.get(actual) if actual and actual in r else None
        rows.append({"Transaction_ID":tid,"Dataset_ID":dataset_id,"Transaction_Amount":r.get("Amount",r.get("Transaction_Amount",0)),"Transaction_Type":r.get("Transaction_Type",r.get("Type","Unknown")),"Transaction_Date":str(r.get("Transaction_Date",r.get("Date",""))),"Actual_Label":act,"Predicted_Label":"Fraud" if int(r.Predicted_Label)==1 else "Legitimate","Prediction_Probability":float(r.Prediction_Probability),"Risk_Score":int(r.Risk_Score),"Risk_Category":r.Risk_Category,"Created_At":now()})
    db.append("Transactions",rows,"Transaction_ID")
    alerts=[{"Alert_ID":str(uuid.uuid4()),"Transaction_ID":r["Transaction_ID"],"Alert_Level":r["Risk_Category"],"Alert_Status":"Open","Reviewed_By":"","Created_At":now(),"Reviewed_At":""} for r in rows if r["Risk_Category"] in ("High","Medium")]
    db.append("Fraud_Alerts",alerts,"Alert_ID")

def excel_bytes(sheets):
    buffer=io.BytesIO()
    with pd.ExcelWriter(buffer,engine="xlsxwriter",datetime_format="yyyy-mm-dd hh:mm") as writer:
        for name,frame in sheets.items():
            name=name[:31]; frame.to_excel(writer,sheet_name=name,index=False); ws=writer.sheets[name]; ws.freeze_panes(1,0); ws.autofilter(0,0,max(0,len(frame)),max(0,len(frame.columns)-1))
            for i,col in enumerate(frame.columns):
                lengths=frame[col].astype(str).head(1000).str.len(); width=min(42,max(12,len(str(col))+2,int(lengths.quantile(.9))+2 if len(lengths) else 12)); ws.set_column(i,i,width)
            if len(frame.columns): ws.set_row(0,22,writer.book.add_format({"bold":True,"font_color":"white","bg_color":"#183463"}))
    return buffer.getvalue()

def make_pdf(tx,perf):
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet
    buff=io.BytesIO(); doc=SimpleDocTemplate(buff,pagesize=letter); styles=getSampleStyleSheet(); n=len(tx); fraud=int(tx.Predicted_Label.astype(str).str.lower().eq("fraud").sum()) if n else 0
    data=[["Measure","Value"],["Transactions",f"{n:,}"],["Predicted fraud",f"{fraud:,}"],["Legitimate",f"{n-fraud:,}"],["Fraud estimate",f"{fraud/n:.1%}" if n else "—"]]
    table=Table(data,colWidths=[220,220]); table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#183463")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.grey),("PADDING",(0,0),(-1,-1),8)]))
    parts=[Paragraph("AI-Based Financial Transaction Fraud Detection System",styles["Title"]),Spacer(1,16),Paragraph("Fraud risk summary · Decision support only",styles["Heading2"]),table,Spacer(1,16),Paragraph("Predictions are model estimates and require human review. Anomaly results are not confirmed fraud labels.",styles["BodyText"]),Spacer(1,14),Paragraph("Model performance",styles["Heading2"])]
    if not perf.empty: parts.append(Table([list(perf.columns)]+perf.tail(5).astype(str).values.tolist(),repeatRows=1))
    doc.build(parts); return buff.getvalue()


if page=="Dashboard":
    page_header("SENTINEL ? RISK OPERATIONS","Transaction intelligence","Monitor model-scored activity, review exposure, and prioritize the next investigation.")
    tx=transactions_df(); tx["_parsed_date"]=pd.to_datetime(tx.Transaction_Date,errors="coerce"); valid_dates=tx._parsed_date.dropna()
    f1,f2,f3=st.columns([1.15,1.15,1.7])
    if len(valid_dates):
        date_range=f1.date_input("Transaction window",value=(valid_dates.min().date(),valid_dates.max().date()),min_value=valid_dates.min().date(),max_value=valid_dates.max().date(),key="dash_range")
        if isinstance(date_range,tuple) and len(date_range)==2: tx=tx[tx._parsed_date.dt.date.between(date_range[0],date_range[1])]
    else: f1.caption("Transaction window ? all available")
    types=sorted(tx.Transaction_Type.dropna().astype(str).unique()) if len(tx) else []
    chosen=f2.selectbox("Transaction type",["All types"]+types,key="dash_type")
    if chosen!="All types": tx=tx[tx.Transaction_Type.astype(str)==chosen]
    model_ready=MODEL_PATH.exists(); alert_count=int(db.read("Fraud_Alerts").Alert_Status.astype(str).eq("Open").sum())
    f3.markdown(f'<div class="statusline" style="margin-top:27px"><span class="statusdot"></span><span>Excel ledger connected</span><span style="margin-left:auto">Model {"ready" if model_ready else "not trained"} ? {alert_count:,} open reviews</span></div>',unsafe_allow_html=True)
    total=len(tx); mask=tx.Predicted_Label.astype(str).str.lower().eq("fraud"); fraud=int(mask.sum()); amount=pd.to_numeric(tx.Transaction_Amount,errors="coerce").fillna(0); risk=pd.to_numeric(tx.Risk_Score,errors="coerce"); high=int(tx.Risk_Category.astype(str).eq("High").sum()); avg_risk=risk.mean() if risk.notna().any() else float("nan")
    st.markdown('<div class="section-kicker">Portfolio snapshot</div>',unsafe_allow_html=True)
    row1=st.columns(3); row1[0].metric("Transactions in view",f"{total:,}",help="Persisted predictions matching the selected filters"); row1[1].metric("Flagged by model",f"{fraud:,}",help="Predictions are risk signals and require analyst review"); row1[2].metric("Flag rate",f"{fraud/total:.1%}" if total else "?",help="Predicted fraud divided by scored transactions in view")
    row2=st.columns(3); row2[0].metric("Flagged transaction value",f"{amount[mask].sum():,.2f}",help="Source amount units; currency is not inferred"); row2[1].metric("High-risk queue",f"{high:,}",help="Risk score of 61?100"); row2[2].metric("Mean risk score",f"{avg_risk:.1f} / 100" if pd.notna(avg_risk) else "?",help="Model risk score, separate from prediction probability")
    st.markdown('<div class="section-kicker" style="margin:24px 0 8px">Activity & exposure</div>',unsafe_allow_html=True)
    if total:
        left,right=st.columns([1.15,.85],gap="medium")
        with left:
            dated=tx[tx._parsed_date.notna()].copy()
            if len(dated):
                dated["Day"]=dated._parsed_date.dt.floor("D"); trend=dated.groupby(["Day","Predicted_Label"],as_index=False).size().rename(columns={"size":"Transactions"}); fig=px.area(trend,x="Day",y="Transactions",color="Predicted_Label",title="Scored activity over time",color_discrete_map={"Fraud":"#e87979","Legitimate":"#73d6c2"}); fig.update_traces(line_width=2); st.plotly_chart(polish_chart(fig,340),use_container_width=True)
            else:
                fig=px.histogram(tx,x="Risk_Score",color="Risk_Category",nbins=24,title="Risk score distribution",color_discrete_map={"High":"#e87979","Medium":"#e8b86d","Low":"#73d6c2"}); st.plotly_chart(polish_chart(fig,340),use_container_width=True)
        with right:
            counts=tx.Predicted_Label.astype(str).value_counts().rename_axis("Decision").reset_index(name="Transactions"); fig=px.pie(counts,names="Decision",values="Transactions",title="Model decision mix",hole=.66,color="Decision",color_discrete_map={"Fraud":"#e87979","Legitimate":"#73d6c2"}); fig.update_traces(textposition="outside",textinfo="label+percent",marker={"line":{"color":"#101923","width":3}}); st.plotly_chart(polish_chart(fig,340),use_container_width=True)
        st.markdown('<div class="section-kicker" style="margin:20px 0 8px">Transactions requiring attention</div>',unsafe_allow_html=True)
        priority=tx[tx.Risk_Category.astype(str).isin(["High","Medium"])].sort_values("Risk_Score",ascending=False).head(10)
        if len(priority):
            show=[c for c in ["Transaction_ID","Transaction_Date","Transaction_Amount","Transaction_Type","Predicted_Label","Prediction_Probability","Risk_Score","Risk_Category"] if c in priority]; st.dataframe(priority[show],use_container_width=True,hide_index=True)
        else: st.info("No medium or high risk transactions match these filters.")
    else: st.markdown('<div class="panelnote">No scored transactions match these filters. Upload a dataset, train a model, then score transactions to populate this view.</div>',unsafe_allow_html=True)
    perf=db.read("Model_Performance")
    if not perf.empty:
        latest=perf.iloc[-1]; st.markdown('<div class="section-kicker" style="margin:24px 0 8px">Model health ? latest saved evaluation</div>',unsafe_allow_html=True); m1,m2,m3,m4=st.columns([1.2,1,1,1]); m1.markdown(f"**{latest.get('Model_Name','Trained model')}**  \n<span class='panelnote'>Last trained {str(latest.get('Trained_At',''))[:16]}</span>",unsafe_allow_html=True)
        for col,key,label in [(m2,"Recall","Recall"),(m3,"F1_Score","F1 score"),(m4,"PR_AUC","PR-AUC")]:
            value=pd.to_numeric(pd.Series([latest.get(key)]),errors="coerce").iloc[0]; col.metric(label,f"{value:.3f}" if pd.notna(value) else "?")
        st.caption("Held-out evaluation is dataset dependent. Review recall and precision tradeoffs before operational use.")

elif page=="Dataset Upload":
    page_header("DATA WORKSPACE","Bring in transaction data","CSV and Excel files are previewed, validated, and kept in the local uploads folder.")
    file=st.file_uploader("Upload CSV or Excel",type=["csv","xlsx","xls"])
    if file:
        if file.size>MAX_UPLOAD_MB*1024*1024: st.error(f"File exceeds {MAX_UPLOAD_MB} MB.")
        else:
            try:
                if file.name.lower().endswith(".csv"): frame=pd.read_csv(file)
                else:
                    xls=pd.ExcelFile(file); sheet=st.selectbox("Worksheet",xls.sheet_names); frame=pd.read_excel(xls,sheet_name=sheet)
                st.session_state.dataset=frame; st.session_state.dataset_name=file.name; st.session_state.dataset_id="DS-"+uuid.uuid4().hex[:10]
                safe=file.name.replace("..","_").replace("/","_").replace("\\","_"); (UPLOADS/(st.session_state.dataset_id+"_"+safe)).write_bytes(file.getvalue())
                db.append("Datasets",[{"Dataset_ID":st.session_state.dataset_id,"Dataset_Name":file.name,"File_Type":file.name.rsplit(".",1)[-1].upper(),"Total_Records":len(frame),"Total_Columns":len(frame.columns),"Uploaded_By":user["User_ID"],"Uploaded_At":now()}],"Dataset_ID"); log(user["User_ID"],"DATASET_UPLOAD",f"Uploaded {file.name} ({len(frame)} rows)")
            except Exception as e: st.error(f"Could not read file: {e}")
    n=st.number_input("Synthetic demo rows",300,10000,1200,100)
    if st.button("Generate synthetic demo data"):
        st.session_state.dataset=synthetic_data(int(n)); st.session_state.dataset_name="synthetic_demo_test_data.csv"; st.session_state.dataset_id="DS-SYN-"+uuid.uuid4().hex[:8]
        st.session_state.dataset.to_csv(UPLOADS/(st.session_state.dataset_id+".csv"),index=False)
        db.append("Datasets",[{"Dataset_ID":st.session_state.dataset_id,"Dataset_Name":"synthetic_demo_test_data.csv","File_Type":"CSV · SYNTHETIC TEST DATA","Total_Records":int(n),"Total_Columns":7,"Uploaded_By":user["User_ID"],"Uploaded_At":now()}],"Dataset_ID"); st.success("Synthetic test dataset generated and registered.")
    df=st.session_state.dataset
    if df is not None:
        st.markdown(f"#### {st.session_state.get('dataset_name','Active dataset')} · {len(df):,} rows × {len(df.columns)} columns"); st.dataframe(df.head(30),use_container_width=True,hide_index=True)
        st.dataframe(pd.DataFrame({"Column":df.columns,"Type":df.dtypes.astype(str).values,"Missing":df.isna().sum().values,"Unique":[df[c].nunique() for c in df.columns]}),use_container_width=True,hide_index=True); st.write(f"Duplicate rows: **{df.duplicated().sum():,}**")
        st.download_button("Download source CSV",df.to_csv(index=False).encode(),"source_dataset.csv","text/csv")
    datasets=db.read("Datasets")
    if not datasets.empty: st.subheader("Registered datasets"); st.dataframe(datasets.tail(15),use_container_width=True,hide_index=True)

elif page=="Preprocessing":
    page_header("DATA QUALITY","Preprocessing","Inspect missingness and duplicates before modeling.")
    if usable_dataset():
        df=st.session_state.dataset; st.subheader("Original snapshot"); st.dataframe(df.head(20),use_container_width=True,hide_index=True); st.subheader("Missing values"); st.dataframe(df.isna().sum().rename("Missing").to_frame(),use_container_width=True); st.write(f"Duplicate rows: **{df.duplicated().sum()}**")
        if st.button("Clean dataset",type="primary"):
            clean=df.drop_duplicates().copy()
            for c in clean.select_dtypes(include=np.number): clean[c]=clean[c].fillna(clean[c].median())
            for c in clean.select_dtypes(exclude=np.number):
                mode=clean[c].mode(); clean[c]=clean[c].fillna(mode.iloc[0] if len(mode) else "Unknown")
            st.session_state.cleaned=clean; st.success(f"Removed {len(df)-len(clean)} duplicates and imputed missing values.")
        if st.session_state.get("cleaned") is not None:
            clean=st.session_state.cleaned; st.dataframe(clean.head(20),use_container_width=True,hide_index=True); st.download_button("Download cleaned Excel",excel_bytes({"Cleaned Data":clean}),"cleaned_dataset.xlsx"); st.caption("SMOTE is intentionally not run here; apply resampling to training partitions only.")

elif page=="Exploratory Analysis":
    page_header("DISCOVERY","Exploratory analysis","Charts reflect the current dataset and available fields.")
    if usable_dataset():
        df=st.session_state.dataset.copy(); target=find_target(df); amt=next((c for c in ["Amount","Transaction_Amount","amount"] if c in df),None); dtc=next((c for c in ["Transaction_Date","Date","Timestamp","Time"] if c in df),None); typ=next((c for c in ["Transaction_Type","Type","type"] if c in df),None)
        if typ:
            sel=st.selectbox("Transaction type",["All"]+sorted(df[typ].dropna().astype(str).unique())); df=df if sel=="All" else df[df[typ].astype(str)==sel]
        if target: st.plotly_chart(polish_chart(px.histogram(df,x=target,color=target,title="Fraud label distribution")),use_container_width=True)
        if amt: st.plotly_chart(polish_chart(px.histogram(df,x=amt,color=target if target else None,nbins=40,title="Transaction amount distribution")),use_container_width=True)
        if typ and target: st.plotly_chart(polish_chart(px.histogram(df,x=typ,color=target,barmode="group",title="Label by transaction type")),use_container_width=True)
        if dtc:
            dates=pd.to_datetime(df[dtc],errors="coerce"); valid=df.loc[dates.notna()].copy(); valid["_date"]=dates[dates.notna()].dt.date
            if len(valid): st.plotly_chart(polish_chart(px.histogram(valid,x="_date",color=target if target else None,title="Daily transactions")),use_container_width=True)
        num=df.select_dtypes(include=np.number)
        if num.shape[1]>1: st.plotly_chart(polish_chart(px.imshow(num.corr(),text_auto=".2f",color_continuous_scale="RdBu_r",title="Correlation heatmap")),use_container_width=True)

elif page=="Feature Engineering":
    page_header("FEATURE LAB","Feature engineering","Derive calendar and unusual amount features when the source fields support them.")
    if usable_dataset():
        df=st.session_state.dataset.copy(); date=next((c for c in ["Transaction_Date","Date","Timestamp"] if c in df),None); amount=next((c for c in ["Amount","Transaction_Amount","amount"] if c in df),None)
        if date:
            dt=pd.to_datetime(df[date],errors="coerce"); df["Transaction_Hour"]=dt.dt.hour; df["Transaction_Day"]=dt.dt.day; df["Transaction_Month"]=dt.dt.month
        if amount:
            vals=pd.to_numeric(df[amount],errors="coerce"); df["Unusual_Amount_Z"]=(vals-vals.mean())/(vals.std() or 1)
        st.write("Target columns are removed from model inputs. Transaction identifiers and prior prediction fields are excluded to reduce leakage."); st.dataframe(df.head(25),use_container_width=True,hide_index=True); st.session_state.engineered=df
        st.download_button("Download engineered CSV",df.to_csv(index=False).encode(),"engineered_features.csv","text/csv")

elif page=="Model Training":
    page_header("MODEL STUDIO","Train and evaluate","Supervised training uses a stratified holdout. Unlabeled data uses anomaly detection.")
    if usable_dataset():
        df=st.session_state.get("engineered",st.session_state.dataset); default=find_target(df); opts=[c for c in df.columns if c not in {"Transaction_ID","transaction_id","id","ID"}]
        target=st.selectbox("Fraud label column",["— Unlabeled / anomaly detection —"]+opts,index=opts.index(default)+1 if default in opts else 0); alg=st.selectbox("Algorithm",["Logistic Regression","Decision Tree","Random Forest"])
        if st.button("Train model",type="primary"):
            try:
                with st.spinner("Training and evaluating…"): result=train(df,alg,None if target.startswith("—") else target)
                st.success(f"Saved {result['bundle']['model_name']} model.")
                if result["metrics"]:
                    metric_items=list(result["metrics"].items())
                    for group in (metric_items[:3],metric_items[3:]):
                        for c,(name,val) in zip(st.columns(3),group): c.metric(name.replace("_"," "),f"{val:.3f}")
                    from sklearn.metrics import confusion_matrix
                    cm=confusion_matrix(result["y_test"],result["pred"]); st.subheader("Confusion matrix · true rows × predicted columns"); st.dataframe(pd.DataFrame(cm,index=["Actual legitimate","Actual fraud"],columns=["Predicted legitimate","Predicted fraud"]),use_container_width=True); st.caption("Threshold 0.50. Evaluation is data dependent and is not a guarantee of deployment performance.")
                else: st.info("Anomaly scores are indications only; they are not confirmed fraud labels.")
            except Exception as e: st.error(f"Training could not complete: {e}")

elif page=="Fraud Detection":
    page_header("PREDICTION WORKSPACE","Score a transaction","Review model probability alongside the separate 0–100 risk score. Predictions require human review.")
    if not MODEL_PATH.exists(): st.warning("Train a model first.")
    else:
        import joblib
        bundle=joblib.load(MODEL_PATH); one,many=st.tabs(["Single transaction","Bulk scoring"])
        with one:
            with st.form("single"):
                tid=st.text_input("Transaction ID",value="MANUAL-"+uuid.uuid4().hex[:8]); amount=st.number_input("Transaction amount",min_value=0.0,value=125.0); typ=st.selectbox("Transaction type",["Card","Transfer","Cash","Online","Other"]); date=st.date_input("Transaction date"); extra={}
                for col in bundle["features"]:
                    if col in ["Amount","Transaction_Amount","amount"]: extra[col]=amount
                    elif col in ["Transaction_Type","Type","type"]: extra[col]=typ
                    elif col in ["Transaction_Date","Date"]: extra[col]=str(date)
                    else: extra[col]=st.number_input(col,value=0.0,key="single_"+col)
                go=st.form_submit_button("Predict risk",type="primary")
            if go:
                out=predict(pd.DataFrame([extra]),bundle); out["Transaction_ID"]=tid; out["Amount"]=amount; out["Transaction_Type"]=typ; out["Transaction_Date"]=str(date); r=out.iloc[0]
                st.metric("Estimated risk score",f"{int(r.Risk_Score)}/100",r.Risk_Category+" risk"); st.write("**Prediction:**", "Potentially fraudulent pattern" if int(r.Predicted_Label) else "No fraud pattern flagged"); st.write(f"**Model estimate:** {r.Prediction_Probability:.1%}"); st.caption("Decision support only. Anomaly model probability is a transformed anomaly score.")
                record_predictions(out,st.session_state.get("dataset_id") or "MANUAL"); st.success("Prediction saved to Excel transaction history.")
        with many:
            uploaded=st.file_uploader("Upload CSV or Excel",type=["csv","xlsx"],key="bulk")
            if uploaded:
                bulk=pd.read_csv(uploaded) if uploaded.name.lower().endswith(".csv") else pd.read_excel(uploaded); st.write(f"{len(bulk):,} records"); st.dataframe(bulk.head(10),use_container_width=True,hide_index=True)
                if st.button("Score all rows",type="primary"):
                    try: out=predict(bulk,bundle); record_predictions(out,"BULK-"+uuid.uuid4().hex[:8],find_target(bulk)); st.session_state.bulk_output=out; st.success(f"Scored {len(out):,} rows and saved to Excel.")
                    except Exception as e: st.error(f"Prediction failed: {e}")
            out=st.session_state.get("bulk_output")
            if out is not None: st.dataframe(out,use_container_width=True,hide_index=True); st.download_button("Download scored Excel",excel_bytes({"Scored Transactions":out}),"fraud_predictions.xlsx")

elif page=="Fraud Alerts":
    page_header("REVIEW QUEUE","Fraud alerts","Prioritize medium and high risk for human review; alerts never block transactions.")
    alerts=db.read("Fraud_Alerts"); tx=transactions_df()
    if alerts.empty: st.info("No alerts yet. Medium and high risk predictions appear here.")
    else:
        levels=st.multiselect("Alert level",["High","Medium"],default=["High","Medium"]); search=st.text_input("Search transaction ID"); view=alerts[alerts.Alert_Level.isin(levels)]
        if search: view=view[view.Transaction_ID.astype(str).str.contains(search,case=False,na=False)]
        st.dataframe(view.merge(tx[["Transaction_ID","Transaction_Amount","Predicted_Label","Risk_Score"]],on="Transaction_ID",how="left"),use_container_width=True,hide_index=True)
        opens=view[view.Alert_Status=="Open"]
        if not opens.empty:
            selected=st.selectbox("Mark alert reviewed",opens.Transaction_ID.astype(str).tolist())
            if st.button("Mark reviewed"):
                rec=alerts[alerts.Transaction_ID.astype(str)==selected].iloc[0]; db.update("Fraud_Alerts","Alert_ID",rec.Alert_ID,{"Alert_Status":"Reviewed","Reviewed_By":user["Username"],"Reviewed_At":now()}); st.rerun()

elif page=="Transaction History":
    page_header("TRANSACTION LEDGER","Prediction history","Persisted predictions from the central Excel workbook."); tx=transactions_df()
    if tx.empty: st.info("No scored transactions yet.")
    else:
        search=st.text_input("Search transaction ID"); levels=st.multiselect("Risk category",["Low","Medium","High"],default=["Low","Medium","High"]); view=tx[tx.Risk_Category.isin(levels)]
        if search: view=view[view.Transaction_ID.astype(str).str.contains(search,case=False,na=False)]
        st.dataframe(view.sort_values("Risk_Score",ascending=False),use_container_width=True,hide_index=True); st.download_button("Export CSV",view.to_csv(index=False).encode(),"transaction_history.csv","text/csv"); st.download_button("Export Excel",excel_bytes({"All Transactions":view}),"transaction_history.xlsx")

elif page=="Reports":
    page_header("REPORT CENTER","Export reports","Generate an Excel workbook and concise PDF from stored transaction predictions."); tx=transactions_df(); perf=db.read("Model_Performance"); st.write(f"**Stored predictions:** {len(tx):,} · **Model runs:** {len(perf):,}")
    if st.button("Build Excel report",type="primary"):
        fraud=tx[tx.Predicted_Label.astype(str).str.lower()=="fraud"] if len(tx) else tx; levels=tx.Risk_Category.astype(str) if len(tx) else pd.Series(dtype=str)
        sheets={"Summary Report":pd.DataFrame([{"Total Transactions":len(tx),"Predicted Fraud":len(fraud),"Legitimate":len(tx)-len(fraud),"Flagged Amount":pd.to_numeric(fraud.Transaction_Amount,errors="coerce").sum() if len(fraud) else 0}]),"All Transactions":tx,"Fraudulent Transactions":fraud,"Legitimate Transactions":tx[tx.Predicted_Label.astype(str).str.lower()=="legitimate"] if len(tx) else tx,"High Risk Transactions":tx[levels=="High"] if len(tx) else tx,"Medium Risk Transactions":tx[levels=="Medium"] if len(tx) else tx,"Low Risk Transactions":tx[levels=="Low"] if len(tx) else tx,"Model Performance":perf,"Fraud Analytics":tx.groupby("Risk_Category",dropna=False).size().rename("Transactions").reset_index() if len(tx) else pd.DataFrame()}
        st.session_state.report_bytes=excel_bytes(sheets); st.success("Report workbook is ready.")
    if st.session_state.get("report_bytes"): st.download_button("Download Fraud_Detection_Report.xlsx",st.session_state.report_bytes,"Fraud_Detection_Report.xlsx",mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    if st.button("Build PDF summary"):
        try: st.session_state.pdf_bytes=make_pdf(tx,perf); st.success("PDF summary is ready.")
        except Exception as e: st.error(f"PDF creation failed: {e}")
    if st.session_state.get("pdf_bytes"): st.download_button("Download PDF summary",st.session_state.pdf_bytes,"Fraud_Detection_Summary.pdf","application/pdf")

elif page=="User Management" and is_admin:
    page_header("ADMINISTRATION","User management","Review user access and roles. Password hashes are hidden."); users=db.read("Users"); st.dataframe(users.drop(columns=["Password_Hash"],errors="ignore"),use_container_width=True,hide_index=True); options=users[users.Role.astype(str)!="Admin"]
    if not options.empty:
        uid=st.selectbox("Account",options.User_ID.astype(str).tolist(),format_func=lambda x:options[options.User_ID.astype(str)==x].iloc[0].Username); role=st.selectbox("Role",["User","Admin"]); status=st.selectbox("Status",["Active","Disabled"])
        if st.button("Update account"): db.update("Users","User_ID",uid,{"Role":role,"Account_Status":status}); log(user["User_ID"],"USER_UPDATE",f"Updated {uid}"); st.rerun()
    st.subheader("Activity log"); st.dataframe(db.read("Activity_Logs").tail(100),use_container_width=True,hide_index=True)

elif page=="Settings" and is_admin:
    page_header("ADMINISTRATION","Settings & backups","Local configuration and workbook recovery tools."); st.info("Excel is a local single-writer store. Close the workbook in Excel while the app writes.")
    from database.backup_manager import backup
    if st.button("Create workbook backup"):
        path=backup(); st.success(f"Backup created: {path.name}" if path else "No workbook to back up.")
    st.write("Workbook:",str(db.DB_PATH)); st.write("Uploads:",str(UPLOADS)); st.write("Maximum upload:",f"{MAX_UPLOAD_MB} MB")
